"""Convert temperatures between Celsius, Fahrenheit, and Kelvin."""

from __future__ import annotations

import argparse
import sys

_UNITS = {"c", "f", "k"}
_ABSOLUTE_ZERO_K = 0.0


def _to_celsius(value: float, unit: str) -> float:
    if unit == "c":
        return value
    if unit == "f":
        return (value - 32) * 5 / 9
    return value - 273.15


def _from_celsius(value: float, unit: str) -> float:
    if unit == "c":
        return value
    if unit == "f":
        return value * 9 / 5 + 32
    return value + 273.15


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature value between 'c', 'f', and 'k' (case-insensitive)."""
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in _UNITS:
        raise ValueError(f"Unrecognized unit: {from_unit!r}. Must be one of 'c', 'f', 'k'.")
    if to_unit not in _UNITS:
        raise ValueError(f"Unrecognized unit: {to_unit!r}. Must be one of 'c', 'f', 'k'.")

    if from_unit == "k" and value < _ABSOLUTE_ZERO_K:
        raise ValueError(f"Invalid Kelvin value: {value} is below absolute zero (0K).")

    if from_unit == to_unit:
        return value

    celsius = _to_celsius(value, from_unit)
    result = _from_celsius(celsius, to_unit)

    if to_unit == "k" and result < _ABSOLUTE_ZERO_K:
        raise ValueError(f"Result is below absolute zero (0K): {result}K.")

    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Convert a temperature value between Celsius, Fahrenheit, and Kelvin."
    )
    parser.add_argument("value", type=float, help="Temperature value to convert")
    parser.add_argument(
        "--from", dest="from_unit", required=True, choices=["c", "f", "k"],
        help="Unit to convert from",
    )
    parser.add_argument(
        "--to", dest="to_unit", required=True, choices=["c", "f", "k"],
        help="Unit to convert to",
    )
    args = parser.parse_args(argv)

    try:
        result = convert(args.value, args.from_unit, args.to_unit)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(round(result, 2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
