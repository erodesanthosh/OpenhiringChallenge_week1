"""Day 2: Environment verification script for Domain 1 (Amazon ML Summer School 2026)."""

from __future__ import annotations

import importlib
import json
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


REQUIRED_PACKAGES = ["numpy", "pandas", "scipy", "IPython"]
OPTIONAL_PACKAGES = ["jupyter", "matplotlib", "sklearn"]


def get_command_version(cmd: list[str]) -> str | None:
    """Return the first line of version output for a CLI executable, or None if missing."""
    exe = shutil.which(cmd[0])
    if not exe:
        return None
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=5)
        output = (proc.stdout or proc.stderr or "").strip().splitlines()
        return output[0] if output else exe
    except OSError:
        return None


def inspect_packages(names: list[str]) -> dict[str, str]:
    """Check whether each Python package is importable and record its version."""
    status: dict[str, str] = {}
    for name in names:
        try:
            mod = importlib.import_module(name)
            status[name] = getattr(mod, "__version__", "installed (version unknown)")
        except ImportError:
            status[name] = "NOT INSTALLED"
    return status


def collect_environment_report() -> dict[str, object]:
    """Collect runtime, CLI tool, and ML package diagnostics."""
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "os": platform.platform(),
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "git_version": get_command_version(["git", "--version"]) or "NOT INSTALLED",
        "jupyter_cli": get_command_version(["jupyter", "--version"]) or "NOT INSTALLED (IPython available)",
        "required_packages": inspect_packages(REQUIRED_PACKAGES),
        "optional_packages": inspect_packages(OPTIONAL_PACKAGES),
    }


def main() -> None:
    """Print and persist the environment verification report."""
    report = collect_environment_report()
    print("=== Domain 1 Environment Verification ===")
    print(f"OS              : {report['os']}")
    print(f"Python          : {report['python_version']} ({report['python_executable']})")
    print(f"Git             : {report['git_version']}")
    print(f"Jupyter CLI     : {report['jupyter_cli']}")
    print("\nCore Python Data Packages:")
    for pkg, ver in report["required_packages"].items():
        print(f"  - {pkg:<12}: {ver}")
    print("\nOptional Packages:")
    for pkg, ver in report["optional_packages"].items():
        print(f"  - {pkg:<12}: {ver}")

    out_path = Path(__file__).with_name("env_verification_output.json")
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nSaved verification output to: {out_path.name}")


if __name__ == "__main__":
    main()
