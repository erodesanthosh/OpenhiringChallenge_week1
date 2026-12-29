# Day 1: Baseline Assessment — Programming & Algorithmic Logic

**Challenge:** Challenge 51 – Goldman Sachs India Hackathon (Domain 2 – Software Development & Cloud Technologies)  
**Focus:** Evaluating foundational readiness in software engineering, problem-solving logic, precision arithmetic, and Git workflows.

## 1. Self-Assessment Matrix

| Competency Area | Topics Assessed | Baseline Rating (1–5) | Notes & Observations |
| :--- | :--- | :---: | :--- |
| **Language & Runtime** | Variables, types, `Decimal` vs `float`, modular functions | 4 / 5 | Practiced avoiding IEEE-754 rounding drift in financial calculations using `decimal.Decimal`. |
| **Control Flow & Logic** | Branching rules, `for`/`while` loops, boundary conditions | 4 / 5 | Completed 5 fintech-oriented conditional and loop exercises with unit tests. |
| **Algorithmic Thinking** | Two-pointer/single-pass tracking, binary search, stack validation | 3.5 / 5 | Verified $O(N)$ linear scans and $O(\log N)$ threshold searches. |
| **Developer Tooling** | IDE/editor setup, Python 3.13 CLI, Git branches & remotes | 4 / 5 | Verified `git config`, remote tracking URL, and clean repository layout. |
| **Testing & Code Quality** | `unittest` assertions, input validation, readable docstrings | 4 / 5 | Added explicit error-handling tests alongside happy-path checks. |

## 2. Programming & Logic Diagnostic Questions (Completed)

1. **Floating-Point Precision in Finance:** Why should monetary amounts use `Decimal` or integer minor units (paise/cents) instead of binary `float`?  
   *Answer:* Binary floats cannot represent base-10 fractions like `0.1` or `0.2` exactly (`0.1 + 0.2 != 0.3`), causing subtle ledger discrepancies over thousands of transactions.
2. **Time Complexity of Single-Pass Max Profit:** How can you find the maximum single-trade profit from a daily price list in one pass?  
   *Answer:* Maintain `min_price_so_far` and update `best_profit = max(best_profit, price - min_price_so_far)` in $O(N)$ time and $O(1)$ space.
3. **Why Binary Search Requires Monotonicity:** Can binary search locate a threshold in an unsorted array?  
   *Answer:* No; discarding half the search space is only valid when the array or predicate is monotonic.

## 3. Baseline Summary

- **Overall Readiness:** **19.5 / 25 (78%) — Strong Engineering Baseline**
- **Action Plan for Week 1:** Verify IDE/runtime/Git (`day2_ide_runtime_git_check.py`), complete typed financial I/O (`day3_variables_datatypes_io.py`), solve 5 logic exercises (`day4_conditionals_loops.py`), and record passing test results on GitHub.
