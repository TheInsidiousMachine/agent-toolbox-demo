"""Tests for the password generator."""

import string

import pytest

from tools.passgen import generate_password


def test_generates_password_with_requested_length() -> None:
    password = generate_password(length=32)

    assert len(password) == 32


def test_excludes_symbols_when_disabled() -> None:
    password = generate_password(length=256, use_symbols=False)

    assert not set(password).intersection(string.punctuation)


def test_excludes_digits_when_disabled() -> None:
    password = generate_password(length=256, use_digits=False)

    assert not set(password).intersection(string.digits)


def test_generates_different_passwords() -> None:
    first = generate_password(length=64)
    second = generate_password(length=64)

    assert first != second


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"length": 0}, "length must be at least 1"),
        (
            {"use_letters": False, "use_symbols": False, "use_digits": False},
            "at least one character class must be enabled",
        ),
    ],
)
def test_rejects_invalid_generation_options(
    kwargs: dict[str, int | bool], message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        generate_password(**kwargs)
