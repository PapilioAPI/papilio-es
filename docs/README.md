# Papilio Elasticsearch guide

Bind typed documents to async repositories. Stream bulk actions, iterate a point-in-time snapshot, and manage indices and aliases.

```python
import papilio_es as es

class Book(es.Document):
    title: es.M[str] = es.mapped_field(es.field.Keyword())

    class Index:
        name = "books"

assert Book.index_name() == "books"
```

## Guides

- [Elasticsearch](elasticsearch.md)

## Optional dependencies

- `dishka` — `dishka>=1.8,<2`
- `discovery` — `papilio-helpers==0.1.0.dev0`

## Index deployment

Run index creation at deployment time. A single target uses the native existence check. Multiple names are resolved together, including aliases and data streams. Long sets are split to bound the encoded request size. A concurrent creation counts as an existing index only for Elasticsearch’s resource-already-exists error. Other failures propagate.
