"""Measure the install footprint of skyeai, LiteLLM and LangChain in clean virtual environments.

For each target the script creates a temporary virtual environment with uv, installs the packages
from PyPI, and measures:

- dependencies: the number of installed distributions other than the ones asked for (transitive);
- size: the bytes of the files in ``site-packages``, without ``__pycache__``;
- import: the mean wall time of ``python -c "<import statement>"`` over several runs, each in a
  fresh interpreter. One untimed run comes first, so the bytecode cache exists for every target.

The numbers depend on the machine, the Python version and the versions on PyPI on the day, so the
script prints all three. It needs ``uv`` and network access. Nothing is installed in your
environment.

Usage::

    uv run python scripts/compare_footprint.py
    uv run python scripts/compare_footprint.py --runs 5 --python 3.13 --json out.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import platform
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Target:
    """One row of the comparison.

    Attributes:
        label: Name shown in the table.
        packages: PyPI names passed to the installer.
        statement: Python statement timed for the import.
    """

    label: str
    packages: tuple[str, ...]
    statement: str


TARGETS: tuple[Target, ...] = (
    Target("skyeai", ("skyeai",), "import skye"),
    Target("litellm", ("litellm",), "import litellm"),
    Target("langchain", ("langchain",), "import langchain"),
    Target(
        "langchain + langchain-openai",
        ("langchain", "langchain-openai"),
        "from langchain_openai import ChatOpenAI",
    ),
)


@dataclass
class Result:
    """What was measured for one target; ``error`` is set when a measure failed."""

    label: str
    statement: str
    versions: dict[str, str] = field(default_factory=dict)
    dependencies: int | None = None
    size_bytes: int | None = None
    import_ms_mean: float | None = None
    import_ms_runs: list[float] = field(default_factory=list)
    error: str | None = None


def run(cmd: list[str]) -> str:
    """Run a command and return its standard output; raise ``RuntimeError`` with the error text."""
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)}\n{proc.stderr.strip()}")
    return proc.stdout


def venv_python(venv: Path) -> Path:
    """Path of the interpreter inside a virtual environment."""
    return venv / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def site_packages(python: Path) -> Path:
    """The ``site-packages`` folder of the environment that owns ``python``."""
    return Path(
        run([str(python), "-c", "import sysconfig;print(sysconfig.get_paths()['purelib'])"]).strip()
    )


def folder_size(path: Path) -> int:
    """Total bytes of the files under ``path``, leaving out ``__pycache__`` folders."""
    return sum(
        f.stat().st_size for f in path.rglob("*") if f.is_file() and "__pycache__" not in f.parts
    )


def installed(python: Path) -> dict[str, str]:
    """Installed distributions, name (lower case, ``-``) to version."""
    out = run(["uv", "pip", "list", "--python", str(python), "--format", "json"])
    return {d["name"].lower().replace("_", "-"): d["version"] for d in json.loads(out)}


def import_times(python: Path, statement: str, runs: int) -> list[float]:
    """Wall time in milliseconds of ``runs`` fresh interpreters that execute ``statement``."""
    run([str(python), "-c", statement])  # untimed: writes the bytecode cache
    times: list[float] = []
    for _ in range(runs):
        start = time.perf_counter()
        run([str(python), "-c", statement])
        times.append((time.perf_counter() - start) * 1000)
    return times


def measure(target: Target, python_version: str, runs: int, workdir: Path) -> Result:
    """Create a clean environment for ``target``, install it and take the three measures."""
    result = Result(target.label, target.statement)
    venv = workdir / target.label.replace(" ", "_").replace("+", "and")
    try:
        run(["uv", "venv", "--python", python_version, str(venv)])
        python = venv_python(venv)
        run(["uv", "pip", "install", "--python", str(python), "--quiet", *target.packages])
        packages = installed(python)
        asked = {p.lower().replace("_", "-") for p in target.packages}
        result.versions = {name: packages[name] for name in sorted(asked)}
        result.dependencies = len(packages) - len(asked)
        result.size_bytes = folder_size(site_packages(python))
        runs_ms = import_times(python, target.statement, runs)
        result.import_ms_runs = [round(t, 1) for t in runs_ms]
        result.import_ms_mean = round(statistics.mean(runs_ms), 1)
    except (RuntimeError, OSError, KeyError, ValueError) as exc:
        result.error = str(exc)[-600:]
    return result


def baseline_ms(python_version: str, runs: int, workdir: Path) -> float:
    """Mean wall time of an interpreter that imports nothing, to read the import times against."""
    venv = workdir / "baseline"
    run(["uv", "venv", "--python", python_version, str(venv)])
    return round(statistics.mean(import_times(venv_python(venv), "pass", runs)), 1)


def table(results: list[Result], baseline: float, date: str, python_version: str) -> str:
    """Render the results as a Markdown table, with a line for the context of the measure."""
    lines = [
        "| Package | Version | Dependencies | Installed size | Import time "
        "| Above an empty interpreter | Statement timed |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in results:
        versions = ", ".join(f"{n} {v}" for n, v in r.versions.items()) or "-"
        if r.error is not None:
            lines.append(
                f"| {r.label} | {versions} | failed | failed | failed | failed | `{r.statement}` |"
            )
            continue
        assert r.size_bytes is not None and r.import_ms_mean is not None
        extra = r.import_ms_mean - baseline
        above = f"{extra:.0f} ms" if extra >= 1 else "within noise"
        lines.append(
            f"| {r.label} | {versions} | {r.dependencies} | {r.size_bytes / 1e6:.1f} MB "
            f"| {r.import_ms_mean:.0f} ms | {above} | `{r.statement}` |"
        )
    lines.append("")
    lines.append(
        f"Measured on {date} with Python {python_version} on "
        f"{platform.system()} {platform.machine()}. Import time is the mean of "
        f"fresh-interpreter runs; an empty interpreter takes {baseline:.0f} ms. "
        '"Above an empty interpreter" is the difference of the two; a value under 1 ms '
        "is within the noise of the measure."
    )
    return "\n".join(lines)


def main() -> int:
    """Run the comparison, print the table and optionally write the raw numbers as JSON."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0] if __doc__ else None)
    parser.add_argument(
        "--runs", type=int, default=5, help="timed import runs per target (default 5)"
    )
    parser.add_argument(
        "--python", default="3.13", help="Python version for the environments (default 3.13)"
    )
    parser.add_argument("--json", type=Path, help="write the raw results to this file")
    args = parser.parse_args()
    if shutil.which("uv") is None:
        print("uv is required: https://docs.astral.sh/uv/", file=sys.stderr)
        return 2
    date = dt.date.today().isoformat()
    with tempfile.TemporaryDirectory(prefix="skye-footprint-") as tmp:
        workdir = Path(tmp)
        baseline = baseline_ms(args.python, args.runs, workdir)
        results = [measure(t, args.python, args.runs, workdir) for t in TARGETS]
    print(table(results, baseline, date, args.python))
    failed = [r for r in results if r.error is not None]
    for r in failed:
        print(f"\nFAILED {r.label}: {r.error}", file=sys.stderr)
    if args.json:
        payload = {
            "date": date,
            "python": args.python,
            "baseline_ms": baseline,
            "results": [asdict(r) for r in results],
        }
        args.json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
