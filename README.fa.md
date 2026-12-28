<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Elasticsearch">
  </picture>
  <h1>Papilio Elasticsearch</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

مدل سند، جست‌وجو، عملیات گروهی، پیمایش PIT و مدیریت ایندکس‌های Elasticsearch.

نگاشت فیلدها را روی سند تعریف کنید و ساخت ایندکس را جدا از مسیر درخواست اجرا کنید. جست‌وجو و ثبت گروهی از کلاینت Elasticsearch استفاده می‌کنند.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
import papilio_es as es

class Book(es.Document):
    title: es.M[str] = es.mapped_field(es.field.Keyword())

    class Index:
        name = "books"

assert Book.index_name() == "books"
```

## امکانات اختیاری

`dishka`, `discovery`

نمونهٔ نصب

```sh
python -m pip install ".[dishka]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-es/issues)
