"""Generate cryptographically secure random passwords."""

import argparse
import secrets
import string
from collections.abc import Sequence


def generate_password(
    length: int = 16,
    use_symbols: bool = True,
    use_digits: bool = True,
    use_letters: bool = True,
) -> str:
    """Return a cryptographically secure random password.

    ``use_letters`` is exposed for callers that need a symbols- or digits-only
    password; the command-line interface always includes letters.
    """
    if length < 1:
        raise ValueError("length must be at least 1")

    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError("at least one character class must be enabled")

    return "".join(secrets.choice(characters) for _ in range(length))


def _positive_integer(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--length",
        type=_positive_integer,
        default=16,
        metavar="N",
        help="characters per password (default: 16)",
    )
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="exclude punctuation symbols",
    )
    parser.add_argument(
        "--no-digits", action="store_true", help="exclude digits")
    parser.add_argument(
        "--count",
        type=_positive_integer,
        default=1,
        metavar="N",
        help="number of passwords to generate (default: 1)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the password generator command-line interface."""
    args = build_parser().parse_args(argv)
    for _ in range(args.count):
        print(
            generate_password(
                length=args.length,
                use_symbols=not args.no_symbols,
                use_digits=not args.no_digits,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
