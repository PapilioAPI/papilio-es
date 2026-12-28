from collections.abc import Generator
from dataclasses import dataclass
from typing import cast
from urllib.parse import quote

from elasticsearch import BadRequestError

from .._by_query import ByQueryResult, Conflicts, by_query
from .._document import Document
from .._engine import Engine
from .._errors import error


@dataclass(frozen=True, slots=True)
class CreateResult:
    created: tuple[str, ...]
    existing: tuple[str, ...]


def exact_name(name: str) -> None:
    if not name or name == "_all" or any(char in name for char in "*,?"):
        raise ValueError(
            f"Expected an exact Elasticsearch index or alias name: {name!r}"
        )


async def create(
    engine: Engine,
    model: type[Document],
    /,
    *,
    name: str | None = None,
) -> None:
    """Create one concrete index from the document definition."""
    target = model.index_name() if name is None else name
    exact_name(target)
    await _create_index(engine, model, target)


async def _create_index(engine: Engine, model: type[Document], target: str) -> None:
    body = model.index_definition()
    response = await engine.native.indices.create(index=target, body=body)
    if not response["acknowledged"]:
        raise RuntimeError(f"Elasticsearch did not acknowledge creating {target!r}.")


def _name_groups(names: tuple[str, ...]) -> Generator[str, None, None]:
    # Elasticsearch limits the entire request line to 4 KB by default.
    group: list[str] = []
    size = 0
    for name in names:
        encoded = quote(name, safe="")
        if group and size + len(encoded) > 3800:
            yield ",".join(group)
            group.clear()
            size = 0
        group.append(encoded)
        size += len(encoded) + 1
    if group:
        yield ",".join(group)


async def _existing_names(engine: Engine, names: tuple[str, ...]) -> set[str]:
    """Resolve indices, aliases and data streams together."""
    if len(names) == 1:
        exists = await engine.native.indices.exists(index=names[0])
        return {names[0]} if exists else set()

    found: set[str] = set()
    for group in _name_groups(names):
        # The 9.6 client sends POST for resolve_index. Earlier 9.x servers
        # only accept GET, which is supported across both versions.
        response = await engine.native.perform_request(
            "GET",
            f"/_resolve/index/{group}",
            params={
                "ignore_unavailable": "true",
                "expand_wildcards": "all",
                "filter_path": "indices.name,aliases.name,data_streams.name",
            },
        )
        for records in response.body.values():
            found.update(item["name"] for item in records)
    return found


async def create_missing(engine: Engine, /, *models: type[Document]) -> CreateResult:
    """Ensure each declared target exists, keeping existing targets intact."""
    targets: dict[str, type[Document]] = {}
    for model in models:
        name = model.index_name()
        exact_name(name)
        if name in targets:
            raise ValueError(
                f"More than one declaration for Elasticsearch index {name!r}."
            )
        targets[name] = model

    names = tuple(targets)
    known = await _existing_names(engine, names)
    created: list[str] = []
    existing: list[str] = []
    for name, model in targets.items():
        if name in known:
            existing.append(name)
            continue
        try:
            await _create_index(engine, model, name)
        except BadRequestError as exc:
            # Another deployer can win the race after the lookup.
            if error(exc).code != "resource_already_exists_exception":
                raise
            existing.append(name)
        else:
            created.append(name)
    created_tuple = tuple(created)
    existing_tuple = tuple(existing)
    return CreateResult(created_tuple, existing_tuple)


async def reindex(
    engine: Engine,
    source: str,
    target: str,
    /,
    *,
    conflicts: Conflicts = "abort",
    refresh: bool = False,
) -> ByQueryResult:
    """Copy documents into a prepared index without overwriting existing IDs."""
    exact_name(source)
    exact_name(target)
    if source == target:
        raise ValueError("The source and destination index must differ.")
    await _require_concrete(engine, target)
    request = engine.native.reindex(
        source={"index": source},
        dest={"index": target, "op_type": "create"},
        conflicts=conflicts,
        refresh=refresh,
    )
    result = await by_query(request)
    return result


async def switch_alias(
    engine: Engine, alias: str, previous: str, target: str, /
) -> None:
    """Switch one existing alias to a new index in one cluster update."""
    for name in (alias, previous, target):
        exact_name(name)
    if previous == target:
        raise ValueError("The previous and new index must differ.")
    await _require_concrete(engine, target)
    current = await engine.native.indices.get_alias(name=alias)
    if set(current) != {previous}:
        raise ValueError(f"Expected {alias!r} to point only to {previous!r}.")
    settings = cast(dict[str, object], current[previous]["aliases"][alias])
    response = await engine.native.indices.update_aliases(
        actions=[
            {"remove": {"index": previous, "alias": alias, "must_exist": True}},
            {
                "add": {
                    **settings,
                    "index": target,
                    "alias": alias,
                    "is_write_index": True,
                }
            },
        ]
    )
    if not response["acknowledged"] or response.body.get("errors"):
        raise RuntimeError(f"Elasticsearch did not confirm switching alias {alias!r}.")


async def _require_concrete(engine: Engine, name: str) -> None:
    existing = await engine.native.indices.get_mapping(index=name)
    if set(existing) != {name}:
        raise ValueError(f"Expected a concrete destination index, got {name!r}.")
