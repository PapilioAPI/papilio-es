from collections.abc import Awaitable, Mapping
from dataclasses import dataclass
from typing import Literal, NotRequired, TypedDict, cast

from elastic_transport import ObjectApiResponse
from elasticsearch import ApiError

from ._errors import ErrorInfo, error_info

Conflicts = Literal["abort", "proceed"]


@dataclass(frozen=True, slots=True)
class ByQueryResult:
    took_ms: int
    timed_out: bool
    total: int
    created: int
    updated: int
    deleted: int
    noops: int
    version_conflicts: int
    failures: tuple[ErrorInfo, ...]
    status: int


class _Failure(TypedDict, total=False):
    index: str
    id: str
    status: int
    cause: object
    reason: object


class ByQueryPayload(TypedDict):
    took: int
    timed_out: bool
    total: int
    created: NotRequired[int]
    updated: NotRequired[int]
    deleted: NotRequired[int]
    noops: NotRequired[int]
    version_conflicts: int
    failures: list[_Failure]


async def by_query(
    request: Awaitable[ObjectApiResponse[ByQueryPayload]],
) -> ByQueryResult:
    try:
        response = await request
    except ApiError as exc:
        body: object = exc.body
        if not isinstance(body, Mapping):
            raise
        metadata = cast(Mapping[str, object], body)
        if (
            not {"took", "timed_out", "total", "version_conflicts", "failures"}
            <= metadata.keys()
        ):
            raise
        typed_metadata = cast(ByQueryPayload, metadata)
        return _result(typed_metadata, exc.status_code)
    return _result(response.body, response.meta.status)


def _result(payload: ByQueryPayload, status: int) -> ByQueryResult:
    errors: list[ErrorInfo] = []
    for failure in payload["failures"]:
        reason = failure.get("reason")
        cause = failure.get("cause", reason)
        failure_status = failure.get("status")
        index = failure.get("index")
        identifier = failure.get("id")
        error = error_info(cause, status=failure_status, index=index, id=identifier)
        errors.append(error)
    failures = tuple(errors)
    created = payload.get("created", 0)
    updated = payload.get("updated", 0)
    deleted = payload.get("deleted", 0)
    noops = payload.get("noops", 0)
    return ByQueryResult(
        took_ms=payload["took"],
        timed_out=payload["timed_out"],
        total=payload["total"],
        created=created,
        updated=updated,
        deleted=deleted,
        noops=noops,
        version_conflicts=payload["version_conflicts"],
        failures=failures,
        status=status,
    )
