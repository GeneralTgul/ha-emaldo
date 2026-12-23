"""Every translation has the same keys as strings.json."""

from __future__ import annotations

import json

import pytest

from conftest import SRC


def keys(node, prefix=""):
    if isinstance(node, dict):
        out = set()
        for key, value in node.items():
            out |= keys(value, f"{prefix}{key}.")
        return out
    return {prefix.rstrip(".")}


STRINGS = keys(json.loads((SRC / "strings.json").read_text(encoding="utf-8")))
LANGUAGES = sorted(p.stem for p in (SRC / "translations").glob("*.json"))


@pytest.mark.parametrize("lang", LANGUAGES)
def test_translation_matches_strings_json(lang):
    found = keys(json.loads((SRC / "translations" / f"{lang}.json").read_text(encoding="utf-8")))
    assert sorted(STRINGS - found) == [], f"{lang}.json is missing keys"
    assert sorted(found - STRINGS) == [], f"{lang}.json has keys strings.json lacks"
