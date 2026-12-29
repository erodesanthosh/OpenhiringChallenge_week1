# Domain 3 – Emerging Technologies: Qualcomm Snapdragon AI Lab Build & Present Challenge 2026 (Challenge 81)

**Organizer:** Qualcomm  
**Week 1 Mandatory Task:** Create project log and record baseline results  
**Expected Evidence:** Learning report with supporting proofs (project log, digital safety & lab readiness audit, hardware/OS inspection output, CLI navigation exercise, and unit test verification).

## Folder Contents

| File | Optional Daily Guidance Mapping | Description |
| :--- | :--- | :--- |
| `day1_baseline_assessment.md` | Day 1 | Baseline assessment in computing fundamentals, edge AI hardware awareness, and digital safety |
| `day2_tools_and_lab_safety.md` | Day 2 | Approved tools verification checklist and hardware/digital lab safety rules |
| `day3_hardware_os_file_basics.py` | Day 3 | Inspects real host CPU/architecture, memory, OS, and disk/filesystem properties and saves snapshot |
| `day4_cli_navigation_lab.py` | Day 4 | Safe cross-platform CLI & file-navigation lab (directory tree creation, path inspection, file hashing, cleanup) |
| `project_log.md` | Day 5 | Formal Week 1 Project Log & Baseline Results (Mandatory Weekly Deliverable) |
| `tests/test_domain3.py` | Verification | Automated `unittest` suite validating Days 3–4 scripts and project log integrity |

## How to Run

```powershell
python day3_hardware_os_file_basics.py
python day4_cli_navigation_lab.py
python -m unittest discover -s tests -v
```
