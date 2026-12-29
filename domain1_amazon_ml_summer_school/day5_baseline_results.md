# Day 5: Week 1 Baseline Results — Amazon ML Summer School 2026

**Challenge:** Challenge 62 – Amazon ML Summer School 2026  
**Domain:** Domain 1 – AI & Data Intelligence  
**Mandatory Weekly Task:** Create a GitHub repository and record baseline results  
**Repository:** `https://github.com/erodesanthosh/OpenhiringChallenge_week1.git`

## 1. Environment Baseline (`day2_env_check.py`)

| Component | Verified Status / Version |
| :--- | :--- |
| **Operating System** | Windows-11-10.0.26300-SP0 |
| **Python Runtime** | `3.13.14` |
| **Git** | `git version 2.53.0.windows.1` |
| **NumPy** | `2.3.5` |
| **Pandas** | `3.0.5` |
| **SciPy** | `1.18.1` |
| **IPython** | `8.39.0` |

## 2. Recorded Exercise & Test Baseline

- **`day3_variables_datatypes_io.py`:** Parsed 3 product records into strongly typed `SampleProductRecord` instances (`str`, `float`, `int`, `bool`); computed `Avg Price = INR 1432.5`, `Avg Rating = 4.43`, `Total Reviews = 2135`, `In Stock = 2`.
- **`day4_conditionals_loops.py`:**
  1. Model score tier (`0.84`): `Strong Baseline`
  2. Feature sample audit: `{'valid': 2, 'missing': 1, 'out_of_range': 2}`
  3. Sliding-window moving average (`w=3`): `[20.0, 30.0, 40.0]`
  4. Gradient descent convergence from `x=10.0` (`lr=0.1`): converged to `3.000041` in `54` iterations
  5. Confusion matrix summary: `{'tp': 2, 'fp': 1, 'tn': 2, 'fn': 1, 'accuracy': 0.6667}`
- **Unit Tests (`tests/test_domain1.py`):** **8 / 8 tests passed** in `2.375s`.

## 3. Next Week's Planned Work (Week 2)

- Practise lists, dictionaries, and tuples on a sample CSV dataset.
- Write reusable cleaning/transformation functions and inspect rows, columns, and dtypes with Pandas.
- Identify missing, duplicate, and inconsistent values and publish a cleaned dataset with README.
