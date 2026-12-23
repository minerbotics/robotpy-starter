"""Shared desktop development tasks. Never deploys or enables a robot."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tomllib
import venv

ROOT = Path(__file__).resolve().parents[1]
PYTHON = (3, 14)
ENV = ROOT / ".venv"
ENV_PYTHON = ENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def robot_requirements(config: Path) -> list[str]:
    """Read the RobotPy configuration rather than hard-coding seasonal versions."""
    with config.open("rb") as file:
        cfg = tomllib.load(file)["tool"]["robotpy"]
    version = cfg["robotpy_version"]
    if not isinstance(version, str) or not version or any(c in version for c in "<>=~*, "):
        raise ValueError("robotpy_version must specify an exact release")
    components = cfg.get("components", cfg.get("robotpy_extras", []))
    extras = "[" + ",".join(components) + "]" if components else ""
    return [f"robotpy{extras}=={version}", *cfg.get("requires", [])]


def run(*args: str | Path) -> None:
    command = [str(arg) for arg in args]
    print("+", subprocess.list2cmdline(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def env_run(*args: str | Path) -> None:
    if not ENV_PYTHON.is_file():
        raise RuntimeError("Run scripts/dev.py setup first.")
    run(ENV_PYTHON, *args)


def setup() -> None:
    if sys.version_info[:2] != PYTHON:
        raise RuntimeError("Use Python 3.14 for this baseline.")
    requirements = robot_requirements(ROOT / "pyproject.toml")
    if not ENV_PYTHON.exists():
        venv.EnvBuilder(with_pip=True).create(ENV)
    env_run("-c", "import sys; assert sys.version_info[:2] == (3, 14), 'Recreate .venv with Python 3.14'")
    env_run("-m", "pip", "install", *requirements, "-r", ROOT / "requirements-dev.txt")
    env_run("-m", "pip", "check")
    print("Desktop environment ready. Select .venv in VS Code.")


def check() -> None:
    env_run("-m", "ruff", "check", ".")
    env_run("-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py")
    env_run("-m", "robotpy", "test")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=["setup", "sync", "sim", "test", "lint", "check", "format"])
    parser.add_argument("paths", nargs="*", help="Explicit file paths for format")
    args = parser.parse_args()
    if (args.task == "format") != bool(args.paths):
        parser.error("Provide paths only when formatting; at least one path is required.")
    try:
        match args.task:
            case "setup":
                setup()
            case "sync":
                env_run("-m", "robotpy", "sync")
            case "sim":
                env_run("-m", "robotpy", "sim")
            case "test":
                env_run("-m", "robotpy", "test")
            case "lint":
                env_run("-m", "ruff", "check", ".")
            case "check":
                check()
            case "format":
                env_run("-m", "ruff", "format", "--", *args.paths)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"Task failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
