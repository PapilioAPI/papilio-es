# Papilio Elasticsearch architecture

Bind typed documents to async repositories. Stream bulk actions, iterate a point-in-time snapshot, and manage indices and aliases.

## Usage boundary

Declare mappings on documents. Run index deployment separately from request handling. Bulk operations and searches use the Elasticsearch client.

## Package boundary

The repository builds `papilio_es` from the directory of the same name at the repository root. Start at [the public API](papilio_es/__init__.py).

The package groups its public code under `dishka`, `exceptions.py`, `indices`.

## Family dependencies

```mermaid
graph LR

    papilio-es -. optional .-> papilio-helpers
```

## Import migration

This project owns the `elasticsearch` functionality extracted from `papilio-search`. Import it through `papilio_es`. [See usage](docs/README.md).
