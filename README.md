<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Elasticsearch">
  </picture>
  <h1>Papilio Elasticsearch</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-es/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-es?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-es/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-es/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Bind typed documents to async repositories. Stream bulk actions, iterate a point-in-time snapshot, and manage indices and aliases.

Declare mappings on documents. Run index deployment separately from request handling. Bulk operations and searches use the Elasticsearch client.

## Installation

```sh
python -m pip install papilio-es
```

## Quickstart

Define a Persian text field and a default status locally. Declaring the repository does not connect to a cluster.

```python
import papilio_es as es


class Product(es.Document):
    title: es.M[str] = es.mapped_field(es.field.Text(analyzer="persian"))
    active: es.M[bool] = es.mapped_field(default=True)

    class Index:
        name = "products"


class Products(es.Repo[Product]):
    pass
```

## Optional features

`dishka`, `discovery`

```sh
python -m pip install "papilio-es[dishka]"
```

## Guides

- [Elasticsearch](https://github.com/PapilioAPI/papilio-es/blob/main/docs/elasticsearch.md)

## Related packages

[`papilio-ts`](https://github.com/PapilioAPI/papilio-ts) · [`papilio-qdrant`](https://github.com/PapilioAPI/papilio-qdrant) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-es/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-es/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-es/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-es/blob/main/SECURITY.md)
