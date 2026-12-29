# BIT Open Hiring Challenges — Week 1 (Days 1–5)

**Student:** Santhosh S  
**Repository:** `OpenhiringChallenge_week1`  
**Reporting Period:** Week 1 (Days 1–5)

This repository contains all mandatory Week 1 deliverables, optional daily learning exercises, automated verification tests, and baseline logs for the three selected BIT Open Hiring Challenges across Domains 1, 2, and 3.

## Selected Challenges

| Domain | Challenge Name | Organizer | Mandatory Week 1 Task | Folder |
| :--- | :--- | :--- | :--- | :--- |
| **Domain 1 – AI & Data Intelligence** | Challenge 62: ML Summer School 2026 | Amazon | Create a GitHub repository and record baseline results | [`domain1_amazon_ml_summer_school/`](./domain1_amazon_ml_summer_school/) |
| **Domain 2 – Software Development & Cloud Technologies** | Challenge 51: India Hackathon | Goldman Sachs | Create GitHub repository and record baseline results | [`domain2_goldman_sachs_india_hackathon/`](./domain2_goldman_sachs_india_hackathon/) |
| **Domain 3 – Emerging Technologies** | Challenge 81: Snapdragon AI Lab Build & Present Challenge 2026 | Qualcomm | Create project log and record baseline results | [`domain3_qualcomm_snapdragon_ai_lab/`](./domain3_qualcomm_snapdragon_ai_lab/) |

## Quick Verification

Run all Week 1 scripts and unit tests across all three domains from the repository root:

```powershell
python -m unittest discover -s domain1_amazon_ml_summer_school/tests -v
python -m unittest discover -s domain2_goldman_sachs_india_hackathon/tests -v
python -m unittest discover -s domain3_qualcomm_snapdragon_ai_lab/tests -v
```

Each domain directory includes its own `README.md`, daily exercises (Days 1–4), Day 5 baseline results / project log, and automated test suite.
