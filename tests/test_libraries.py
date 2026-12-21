"""Imports every library of the image, so that a broken or missing one is found at once."""

import importlib
import os
import tomllib
from importlib.metadata import packages_distributions
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

PROJECT = Path(__file__).parents[1] / "pyproject.toml"


def libraries(groups: dict, name: str) -> list[str]:
    """Names of the libraries of a group and of the groups it includes."""
    found: list[str] = []
    for entry in groups[name]:
        if isinstance(entry, dict):
            found += libraries(groups, entry["include-group"])
        else:
            found.append(canonicalize_name(Requirement(entry).name))
    return found


# extra modules that a library installs for others, and that need something else to open
OPTIONAL = {"adbc_driver_duckdb"}

GROUPS = tomllib.loads(PROJECT.read_text(encoding="utf-8"))["dependency-groups"]
MODULES: dict[str, list[str]] = {}
for module, distributions in packages_distributions().items():
    for distribution in distributions:
        public = module.isidentifier() and not module.startswith("_")
        if public and module not in OPTIONAL:
            MODULES.setdefault(canonicalize_name(distribution), []).append(module)


@pytest.mark.filterwarnings("ignore")
@pytest.mark.parametrize("library", libraries(GROUPS, os.environ["VARIANT"]))
def test_library_can_be_imported(library: str) -> None:
    assert library in MODULES, f"{library} is not installed"
    for module in MODULES[library]:
        importlib.import_module(module)
