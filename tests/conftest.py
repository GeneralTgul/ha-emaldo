"""Load the pure helper modules straight from their files.

``custom_components/emaldo/__init__.py`` imports Home Assistant, so importing
``custom_components.emaldo.uid_base`` would pull in all of HA. The helpers
tested here have no HA imports, so each file is loaded on its own instead.
"""

from __future__ import annotations

import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "custom_components" / "emaldo"


def load(name: str):
    """Load custom_components/emaldo/<name>.py as a standalone module."""
    spec = spec_from_file_location(f"emaldo_test_{name}", SRC / f"{name}.py")
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module
