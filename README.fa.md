<div align="center" dir="rtl">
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
    <a href="https://github.com/PapilioAPI/papilio-es/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-es/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

مدل سند، جست‌وجو، عملیات گروهی، پیمایش PIT و مدیریت ایندکس‌های Elasticsearch.

نگاشت فیلدها را روی سند تعریف کنید و ساخت ایندکس را جدا از مسیر درخواست اجرا کنید. جست‌وجو و ثبت گروهی از کلاینت Elasticsearch استفاده می‌کنند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-es
```

</div>

## نمونهٔ استفاده

فیلد متن با تحلیلگر فارسی و وضعیت پیش‌فرض را تعریف کنید. تعریف مخزن به اتصال به کلاستر نیازی ندارد.

<div dir="ltr">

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

</div>

## امکانات اختیاری

`dishka`, `discovery`

<div dir="ltr">

```sh
python -m pip install "papilio-es[dishka]"
```

</div>

## راهنماهای کاربردی

- [Elasticsearch](https://github.com/PapilioAPI/papilio-es/blob/main/docs/elasticsearch.md)

## بسته‌های مرتبط

[`papilio-ts`](https://github.com/PapilioAPI/papilio-ts) · [`papilio-qdrant`](https://github.com/PapilioAPI/papilio-qdrant) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-es/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-es/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-es/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-es/blob/main/SECURITY.md)

</div>
