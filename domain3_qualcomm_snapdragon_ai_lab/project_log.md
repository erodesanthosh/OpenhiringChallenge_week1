# Week 1 Project Log & Baseline Results — Qualcomm Snapdragon AI Lab Build & Present Challenge 2026

**Challenge:** Challenge 81 – Snapdragon AI Lab Build & Present Challenge 2026  
**Organizer:** Qualcomm  
**Domain:** Domain 3 – Emerging Technologies  
**Mandatory Weekly Task:** Create project log and record baseline results  
**Repository:** `https://github.com/erodesanthosh/OpenhiringChallenge_week1.git`

## 1. Daily Activity Log (Week 1: Days 1–5)

| Day | Activity Completed | Artifact / Evidence | Status |
| :---: | :--- | :--- | :---: |
| **Day 1** | Completed baseline assessment in computing fundamentals, edge-AI compute roles (CPU/GPU/NPU), and digital safety | `day1_baseline_assessment.md` | Completed |
| **Day 2** | Audited approved tools (Python 3.13.14, ONNX Runtime 1.30.0, Git 2.53.0) and verified lab/digital safety checklist | `day2_tools_and_lab_safety.md` | Completed |
| **Day 3** | Inspected live host hardware, OS, memory, and filesystem metrics via Python | `day3_hardware_os_file_basics.py`, `system_baseline_snapshot.json` | Completed |
| **Day 4** | Practised CLI & sandboxed file navigation, relative path discovery, and SHA-256 verification | `day4_cli_navigation_lab.py` | Completed |
| **Day 5** | Compiled formal Week 1 project log, verified all unit tests, and pushed to GitHub | `project_log.md`, `tests/test_domain3.py` | Completed |

## 2. Recorded Hardware & OS Baseline (`day3_hardware_os_file_basics.py`)

| System Metric | Measured Baseline Value |
| :--- | :--- |
| **OS / Release** | `Windows 11 (10.0.26300)` |
| **Architecture** | `AMD64` (`Intel64 Family 6 Model 140 Stepping 1, GenuineIntel`) |
| **CPU Cores** | `2` physical / `4` logical |
| **Total RAM / Available** | `7.79 GB` total / `0.85 GB` available at capture |
| **Workspace Drive (`D:\`)** | `158.94 GB` total / `98.31 GB` free |

## 3. CLI Navigation & Automated Test Results

- **`day4_cli_navigation_lab.py`:** Created isolated sandbox tree (`configs/device_profile.txt`, `logs/sensor_boot.log`), verified SHA-256 digest (`fd7514084115725a26f12dc0f2503b465036b4f53d4bd4870986aac3708ca086`), and confirmed clean sandbox removal (`Sandbox cleaned up: True`).
- **Unit Tests (`tests/test_domain3.py`):** **2 / 2 tests passed** in `0.108s`.

## 4. Next Week's Planned Work (Week 2)

- Study IP addressing, DNS, ports, and HTTP/HTTPS client-server communication.
- Draw a device-to-server communication diagram and complete the Week 2 network fundamentals worksheet using approved local/sample tools.
