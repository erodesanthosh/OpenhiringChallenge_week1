"""Day 3: Inspect computer hardware, OS, and filesystem basics."""

from __future__ import annotations

import json
import os
import platform
import shutil
from datetime import datetime, timezone
from pathlib import Path

import psutil


def collect_system_profile(target_dir: Path) -> dict[str, object]:
    """Collect real hardware, OS, memory, and filesystem baseline metrics."""
    resolved = target_dir.resolve()
    disk = shutil.disk_usage(resolved)
    vm = psutil.virtual_memory()
    gb = 1024**3

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "os_name": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor() or "Unknown",
        "logical_cpu_cores": os.cpu_count() or 0,
        "physical_cpu_cores": psutil.cpu_count(logical=False) or 0,
        "ram_total_gb": round(vm.total / gb, 2),
        "ram_available_gb": round(vm.available / gb, 2),
        "workspace_drive_anchor": resolved.anchor,
        "disk_total_gb": round(disk.total / gb, 2),
        "disk_free_gb": round(disk.free / gb, 2),
    }


def main() -> None:
    """Print and record hardware, OS, and filesystem baseline snapshot."""
    workspace = Path(__file__).resolve().parent
    profile = collect_system_profile(workspace)

    print("=== Day 3: Hardware, OS & File System Basics ===")
    for key, val in profile.items():
        print(f"{key:<24}: {val}")

    out_path = workspace / "system_baseline_snapshot.json"
    out_path.write_text(json.dumps(profile, indent=2), encoding="utf-8")
    print(f"\nSaved system snapshot to: {out_path.name}")


if __name__ == "__main__":
    main()
