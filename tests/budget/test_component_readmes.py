"""The README of each component folder stays in the repository, out of the wheel and the sdist.
Each `src/skye/<component>/README.md` is a map for someone reading the code. `pyproject.toml`
excludes it from both builds, and it must not be ignored by git.
"""

from __future__ import annotations

import subprocess
import tomllib

from tests.budget import measure

ROOT = measure.ROOT
PATTERN = "src/skye/*/README.md"


def _build_targets() -> dict:
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    return data["tool"]["hatch"]["build"]["targets"]


def test_the_wheel_and_the_sdist_exclude_the_component_readmes():
    targets = _build_targets()
    assert PATTERN in targets["wheel"]["exclude"]
    assert PATTERN in targets["sdist"]["exclude"]


def test_every_component_has_a_readme_tracked_by_git():
    folders = [p for p in (ROOT / "src" / "skye").iterdir() if (p / "README.md").exists()]
    assert folders, "no component README found"
    for folder in folders:
        rel = str((folder / "README.md").relative_to(ROOT))
        ignored = subprocess.run(["git", "check-ignore", "-q", rel], cwd=ROOT).returncode == 0
        assert not ignored, f"{rel} is ignored by git"
