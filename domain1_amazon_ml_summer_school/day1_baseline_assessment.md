# Day 1: Baseline Assessment — Python, Logic & Data Literacy

**Challenge:** Challenge 62 – Amazon ML Summer School 2026 (Domain 1 – AI & Data Intelligence)  
**Focus:** Evaluating foundational readiness in Python programming, mathematical logic, and data literacy.

## 1. Self-Assessment Matrix

| Competency Area | Topics Assessed | Baseline Rating (1–5) | Notes & Observations |
| :--- | :--- | :---: | :--- |
| **Python Basics** | Variables, primitive types, string formatting, input/output | 4 / 5 | Comfortable with `int`, `float`, `str`, `bool`, and f-strings; practiced explicit type validation. |
| **Control Flow & Logic** | `if`/`elif`/`else`, boolean algebra, `for`/`while` loops | 4 / 5 | Solved 5 structured conditional/loop problems including edge cases (`0`, negative values, empty inputs). |
| **Data Structures** | Lists, tuples, dictionaries, sets, list comprehensions | 3.5 / 5 | Ready to apply collections to tabular/CSV cleaning in Week 2. |
| **Data Literacy** | Data types (categorical vs. numerical), missing values, summary stats | 3.5 / 5 | Reviewed mean/median/range and schema checks before diving into Pandas pipelines. |
| **Tooling & Git** | Python CLI, virtual environments, Git init/add/commit/push | 4 / 5 | Verified local Git configuration and remote tracking on GitHub. |

## 2. Logic & Data Literacy Diagnostic Questions (Completed)

1. **Type Safety in Feature Ingestion:** Why should numeric strings (e.g., `"42.5"`) be explicitly parsed and validated before computing means?  
   *Answer:* Leaving numeric columns as strings causes lexicographical sorting (`"9" > "10"`) and raises `TypeError` during arithmetic aggregation.
2. **Loop Termination & Edge Cases:** What happens when computing an average over an empty dataset without a guard?  
   *Answer:* Dividing by `len(data) == 0` triggers `ZeroDivisionError`; functions must validate non-empty inputs early.
3. **Categorical vs. Continuous Features:** Give one example of each in an e-commerce ML dataset.  
   *Answer:* `product_category` (`"Electronics"`, `"Books"`) is categorical; `delivery_time_hours` (`18.5`) is continuous numerical.
4. **Train/Test Leakage Awareness (Concept Preview):** Why must summary normalization parameters be computed on training records rather than the entire dataset?  
   *Answer:* Using test-set statistics during preprocessing leaks future/unseen distribution information into training.

## 3. Baseline Summary

- **Overall Readiness:** **19 / 25 (76%) — Solid Foundation**
- **Action Plan for Week 1:** Complete environment verification (`day2_env_check.py`), reinforce clean I/O (`day3_variables_datatypes_io.py`), solve 5 logic exercises (`day4_conditionals_loops.py`), and publish all code + verified test results to GitHub.
