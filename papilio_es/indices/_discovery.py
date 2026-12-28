from types import ModuleType

from .._document import Document


def from_module(module: ModuleType, /) -> tuple[type[Document], ...]:
    """Select the public document declarations in one module."""
    from papilio_helpers.discovery import classes

    models = classes(module, Document)
    return tuple(models)


def discover(
    package: ModuleType, /, *, name: str = "documents"
) -> tuple[type[Document], ...]:
    """Find document declarations in modules with the given name."""
    from papilio_helpers.discovery import from_path, load_module

    modules = from_path(package)
    documents: list[type[Document]] = []
    for module in modules:
        if module.rsplit(".", 1)[-1] == name:
            loaded = load_module(module)
            declared = from_module(loaded)
            documents.extend(declared)
    return tuple(documents)
