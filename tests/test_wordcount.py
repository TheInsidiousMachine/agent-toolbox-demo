import io

import pytest

from tools.wordcount import count_words, format_counts, main


def test_basic_counting():
    assert count_words("apple banana apple") == {"apple": 2, "banana": 1}


def test_case_insensitivity():
    assert count_words("Apple apple APPLE") == {"apple": 3}


def test_punctuation_stripping():
    assert count_words("Hello, world! Hello... world?") == {
        "hello": 2,
        "world": 2,
    }


def test_empty_input():
    assert count_words("") == {}
    assert count_words("   \n\t  ") == {}


def test_format_counts_sorted_by_count_then_alpha():
    counts = {"banana": 2, "apple": 2, "cherry": 1}
    assert format_counts(counts) == "apple: 2\nbanana: 2\ncherry: 1"


def test_top_limits_output():
    counts = {"a": 5, "b": 4, "c": 3, "d": 2}
    assert format_counts(counts, top=2) == "a: 5\nb: 4"


def test_cli_stdin(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("dog cat dog bird"))
    exit_code = main([])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert out == "dog: 2\nbird: 1\ncat: 1\n"


def test_cli_file(tmp_path, capsys):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("one two two three three three")
    exit_code = main([str(file_path)])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert out == "three: 3\ntwo: 2\none: 1\n"


def test_cli_top_flag(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("a a a b b c"))
    exit_code = main(["--top", "2"])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert out == "a: 3\nb: 2\n"
