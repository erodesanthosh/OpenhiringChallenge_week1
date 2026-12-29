"""Day 2: IDE, runtime, and Git setup verification for Domain 2 (Goldman Sachs India Hackathon)."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def run_cli(cmd: list[str], cwd: Path | None = None) -> str | None:
    """Execute a CLI command and return stripped stdout, or None if unavailable."""
    if not shutil.which(cmd[0]):
        return None
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False, timeout=5)
        out = (proc.stdout or proc.stderr or "").strip()
        return out if proc.returncode == 0 and out else None
    except OSError:
        return None


def collect_dev_environment() -> dict[str, object]:
    """Verify IDE/editor binaries, Python runtime, and Git repository configuration."""
    repo_root = Path(__file__).resolve().parents[1]
    ide_candidates = {
        "vscode_code": shutil.which("code"),
        "antigravity": shutil.which("agy"),
        "notepad_or_editor": shutil.which("notepad"),
    }
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "git_version": run_cli(["git", "--version"]) or "NOT INSTALLED",
        "git_user_name": run_cli(["git", "config", "user.name"], cwd=repo_root) or "UNSET",
        "git_user_email": run_cli(["git", "config", "user.email"], cwd=repo_root) or "UNSET",
        "git_remote_origin": run_cli(["git", "remote", "get-url", "origin"], cwd=repo_root) or "NO ORIGIN",
        "ide_tools_detected": {k: v for k, v in ide_candidates.items() if v},
    }


def main() -> None:
    """Print and save the verified software development toolchain report."""
    info = collect_dev_environment()
    print("=== Domain 2 IDE, Runtime & Git Verification ===")
    for key, val in info.items():
        print(f"{key:<20}: {val}")

    out_path = Path(__file__).with_name("ide_git_verification_output.json")
    out_path.write_text(json.dumps(info, indent=2), encoding="utf-8")
    print(f"\nSaved verification output to: {out_path.name}")


if __name__ == "__main__":
    main()
