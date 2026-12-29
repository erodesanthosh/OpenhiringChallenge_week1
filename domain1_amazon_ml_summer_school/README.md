# Domain 1 – AI & Data Intelligence: Amazon ML Summer School 2026 (Challenge 62)

**Organizer:** Amazon  
**Week 1 Mandatory Task:** Create a GitHub repository and record baseline results  
**Expected Evidence:** Learning report with supporting proofs (code, environment check, exercise outputs, unit test results, and GitHub commit history).

## Folder Contents

| File | Optional Daily Guidance Mapping | Description |
| :--- | :--- | :--- |
| `day1_baseline_assessment.md` | Day 1 | Baseline assessment in Python, logic, and data literacy with diagnostic scorecard |
| `day2_env_check.py` | Day 2 | Verifies Python runtime, Git, and core data-science packages (`numpy`, `pandas`, `scipy`, `ipython`) |
| `day3_variables_datatypes_io.py` | Day 3 | Exercises on variables, Python data types, type casting, and structured I/O for ML datasets |
| `day4_conditionals_loops.py` | Day 4 | Five conditional & loop exercises (grading/classification, prime check, iterative moving average, data validation, matrix summary) |
| `day5_baseline_results.md` | Day 5 | Consolidated Week 1 baseline results and readiness reflection |
| `tests/test_domain1.py` | Verification | Automated `unittest` suite validating Days 2–4 implementations |

## How to Run

```powershell
python day2_env_check.py
python day3_variables_datatypes_io.py
python day4_conditionals_loops.py
python -m unittest discover -s tests -v
```
