"""CLI utility that counts word frequency in text."""

from __future__ import annotations

import argparse
import re
import sys

_WORD_RE = re.compile(r"[a-z0-9]+(?:'[a-z0-9]+)*")


def count_words(text: str) -> dict[str, int]:
    """Count case-insensitive word frequency in text, punctuation stripped.

    Words are runs of alphanumeric characters, allowing internal apostrophes
    (e.g. "don't"). Returns a mapping of word -> count.
    """
    counts: dict[str, int] = {}
    for word in _WORD_RE.findall(text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


def format_counts(counts: dict[str, int], top: int | None = None) -> str:
    """Format word counts as 'word: count' lines, sorted by count desc then
    alphabetically. Limited to the top N entries if top is given."""
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    if top is not None:
        ordered = ordered[:top]
    return "\n".join(f"{word}: {count}" for word, count in ordered)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m tools.wordcount",
        description="Count word frequency in a file or stdin.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="path to a text file; reads from stdin if omitted",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=None,
        help="limit output to the top N most frequent words",
    )
    args = parser.parse_args(argv)

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    counts = count_words(text)
    output = format_counts(counts, top=args.top)
    if output:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
