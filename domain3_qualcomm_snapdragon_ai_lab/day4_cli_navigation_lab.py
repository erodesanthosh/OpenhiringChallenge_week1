"""Day 4: Command-line & file-navigation lab using safe sandboxed pathlib operations."""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path


def run_navigation_exercise(base_dir: Path) -> dict[str, object]:
    """Create a sandbox tree, inspect files, verify SHA-256 digests, and clean up safely."""
    sandbox = (base_dir / "_cli_sandbox_tmp").resolve()
    if sandbox.exists():
        shutil.rmtree(sandbox)

    logs_dir = sandbox / "logs"
    configs_dir = sandbox / "configs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    configs_dir.mkdir(parents=True, exist_ok=True)

    sample_log = logs_dir / "sensor_boot.log"
    sample_cfg = configs_dir / "device_profile.txt"
    sample_log.write_text("INIT NPU_RUNTIME=OK\nTEMP_C=38.4\n", encoding="utf-8")
    sample_cfg.write_text("target=snapdragon_edge_lab\nprecision=int8\n", encoding="utf-8")

    discovered = sorted(str(p.relative_to(sandbox)).replace("\\", "/") for p in sandbox.rglob("*") if p.is_file())
    sha256_log = hashlib.sha256(sample_log.read_bytes()).hexdigest()

    # Clean up temporary sandbox after verification
    shutil.rmtree(sandbox)

    return {
        "created_files": discovered,
        "sensor_log_sha256": sha256_log,
        "sandbox_cleaned": not sandbox.exists(),
    }


def main() -> None:
    """Execute Day 4 CLI & file navigation verification."""
    result = run_navigation_exercise(Path(__file__).resolve().parent)
    print("=== Day 4: CLI & File Navigation Lab ===")
    print("Discovered relative paths:", result["created_files"])
    print("sensor_boot.log SHA-256  :", result["sensor_log_sha256"])
    print("Sandbox cleaned up       :", result["sandbox_cleaned"])


if __name__ == "__main__":
    main()
