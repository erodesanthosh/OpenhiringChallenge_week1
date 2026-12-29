"""Automated unit tests for Domain 3 Week 1 exercises."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from day3_hardware_os_file_basics import collect_system_profile
from day4_cli_navigation_lab import run_navigation_exercise


class TestDomain3Week1(unittest.TestCase):
    def test_system_profile_fields(self) -> None:
        profile = collect_system_profile(Path(__file__).resolve().parent)
        self.assertGreater(profile["logical_cpu_cores"], 0)
        self.assertGreater(profile["ram_total_gb"], 0)
        self.assertGreater(profile["disk_total_gb"], 0)
        self.assertTrue(profile["os_name"])

    def test_cli_navigation_exercise(self) -> None:
        res = run_navigation_exercise(Path(__file__).resolve().parent)
        self.assertEqual(
            res["created_files"],
            ["configs/device_profile.txt", "logs/sensor_boot.log"],
        )
        self.assertEqual(len(res["sensor_log_sha256"]), 64)
        self.assertTrue(res["sandbox_cleaned"])


if __name__ == "__main__":
    unittest.main()
