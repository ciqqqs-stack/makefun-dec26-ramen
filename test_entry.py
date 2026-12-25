#!/usr/bin/env python3
"""Tests for the one-line ramen recipe entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import LINE, MAX_CHARS, validate, write_entry

HERE = Path(__file__).resolve().parent


def test_line_constraints():
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters; limit is 200"
    assert LINE == LINE.strip(), "no leading/trailing padding"
    assert not (LINE[0] == LINE[-1] and LINE[0] in ("'", '"')), "no wrapping quotes"
    assert validate(LINE) == LINE


def test_single_sentence():
    # Exactly one sentence-ending period, at the very end, and no other
    # full stop that would split the recipe into two sentences.
    assert LINE.endswith(".")
    assert LINE.count(".") == 1, "recipe must be a single sentence"
    assert "!" not in LINE and "?" not in LINE


def test_recipe_covers_the_brief():
    lowered = LINE.lower()
    for needle in ("stock", "miso", "ramen", "egg", "chili oil"):
        assert needle in lowered, f"recipe should mention {needle}"


def test_validate_rejects_bad_lines():
    bad_lines = [
        "",
        "   ",
        "two\nlines",
        "carriage\rreturn",
        "x" * (MAX_CHARS + 1),
        "'wrapped'",
        '"wrapped"',
        " leading space",
        "trailing space ",
    ]
    for bad in bad_lines:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate should have rejected: {bad!r}")


def test_validate_boundary_and_error_detail():
    assert MAX_CHARS == 200
    assert validate("x" * MAX_CHARS) == "x" * MAX_CHARS
    try:
        validate("x" * (MAX_CHARS + 3))
    except ValueError as exc:
        assert "3 over" in str(exc), f"error should say how far over: {exc}"
    else:
        raise AssertionError("validate should reject a line 3 over the limit")


def test_write_entry_creates_nested_dir():
    with tempfile.TemporaryDirectory() as tmp:
        nested = Path(tmp) / "deep" / "output"
        path = write_entry(nested)
        assert path == nested / "entry.txt"
        assert path.read_text(encoding="utf-8") == LINE + "\n"
        try:
            write_entry(nested, "x" * (MAX_CHARS + 1))
        except ValueError:
            pass
        else:
            raise AssertionError("write_entry should validate before writing")


def test_readme_quotes_the_line():
    readme = (HERE / "README.md").read_text(encoding="utf-8")
    assert LINE in readme, "README should quote the exact entry line"
    assert f"{len(LINE)} characters" in readme


def test_entry_txt_matches():
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    assert text == LINE + "\n"


def test_main_writes_output():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(HERE / "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert written == LINE + "\n"
        assert LINE in result.stdout
        assert str(len(LINE)) in result.stdout


if __name__ == "__main__":
    test_line_constraints()
    test_single_sentence()
    test_recipe_covers_the_brief()
    test_validate_rejects_bad_lines()
    test_validate_boundary_and_error_detail()
    test_write_entry_creates_nested_dir()
    test_readme_quotes_the_line()
    test_entry_txt_matches()
    test_main_writes_output()
    print(f"All tests passed. Line is {len(LINE)} characters.")
