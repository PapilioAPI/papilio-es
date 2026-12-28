import pytest

pytest.importorskip("elasticsearch")

import elasticsearch  # noqa: E402

import papilio_es as es  # noqa: E402
from papilio_es import exceptions  # noqa: E402


def test_exception_exports_are_the_native_classes() -> None:
    assert es.exceptions is exceptions
    for name in exceptions.__all__:
        assert getattr(exceptions, name) is getattr(elasticsearch, name)
