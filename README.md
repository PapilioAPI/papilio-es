<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Elasticsearch">
  </picture>
  <h1>Papilio Elasticsearch</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Bind typed documents to async repositories. Stream bulk actions, iterate a point-in-time snapshot, and manage indices and aliases.

Declare mappings on documents. Run index deployment separately from request handling. Bulk operations and searches use the Elasticsearch client.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
import papilio_es as es

class Book(es.Document):
    title: es.M[str] = es.mapped_field(es.field.Keyword())

    class Index:
        name = "books"

assert Book.index_name() == "books"
```

## Optional features

`dishka`, `discovery`

Example installation

```sh
python -m pip install ".[dishka]"
```

## Related packages

[`papilio-ts`](https://github.com/PapilioAPI/papilio-ts) · [`papilio-qdrant`](https://github.com/PapilioAPI/papilio-qdrant) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-es/issues)
