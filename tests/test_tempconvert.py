import pytest

from tools.tempconvert import convert


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (0, "c", "f", 32),
        (0, "c", "k", 273.15),
        (100, "c", "f", 212),
        (100, "c", "k", 373.15),
        (32, "f", "c", 0),
        (212, "f", "c", 100),
        (32, "f", "k", 273.15),
        (212, "f", "k", 373.15),
        (273.15, "k", "c", 0),
        (373.15, "k", "c", 100),
        (273.15, "k", "f", 32),
        (373.15, "k", "f", 212),
    ],
)
def test_known_reference_values(value, from_unit, to_unit, expected):
    assert convert(value, from_unit, to_unit) == pytest.approx(expected, abs=1e-2)


@pytest.mark.parametrize("unit", ["c", "f", "k"])
def test_same_unit_passthrough(unit):
    assert convert(42, unit, unit) == 42


def test_case_insensitive_units():
    assert convert(0, "C", "F") == pytest.approx(32)
    assert convert(0, "c", "K") == pytest.approx(273.15)


def test_invalid_from_unit_raises_value_error():
    with pytest.raises(ValueError):
        convert(0, "x", "c")


def test_invalid_to_unit_raises_value_error():
    with pytest.raises(ValueError):
        convert(0, "c", "x")


def test_below_absolute_zero_kelvin_raises_value_error():
    with pytest.raises(ValueError):
        convert(-1, "k", "c")
