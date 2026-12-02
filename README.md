# Student Performance EDA & Duka Electronics Board Visual Report

## Overview

This repository delivers two analytics engagements:
1. **County Education Office (`student_eda.ipynb`):** Exploratory data analysis of 1,200 student records across five counties to identify at-risk learners and guide a learner-support budget proposal.
2. **Duka Electronics Board (`board_report.ipynb`):** A one-page visual report (`reports/duka_board_report.png`), chart makeover (`figures/before.png` vs `figures/after.png`), and Looker Studio dashboard (`dashboard.md`) for H1 2026 sales.

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Generate datasets: `python generate_data.py`
3. Run `student_eda.ipynb` and `board_report.ipynb` from top to bottom.

## Five Key EDA Insights

1. **Overall At-Risk Share:** **3.3%** of learners fall in the `At Risk` band (< 60 average score).
2. **County Disparity:** **Nairobi** / **Kisumu** / **Nakuru** — see `student_eda.ipynb` for the exact county `At Risk` ranking.
3. **Persistent School-Type Gap:** Private school learners score **~8 points** higher on average than public school learners across every attendance band and study-hour quartile.
4. **Strongest Predictors:** `study_hours` and `attendance_pct` show the strongest positive correlations with `average_score`.
5. **Study Hours Trend:** Each additional weekly study hour is associated with roughly a **+1.1-point** increase in `average_score` (observational association, not causation).

## One-Page Board Report

![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

## Board Summary

Duka Electronics delivered **KES 50.9M** in revenue across **1,000 orders** during the first half of 2026. **Nairobi** remains our strongest market, generating **32.0%** of total revenue, while **Laptop** and **Smartphone** lead product earnings. Although **March** peaked at **KES 9.7M**, sales dipped in **February** (**KES 7.2M**), highlighting seasonal volatility. Across both In-Store and Online channels, **Premium** items (KES 28,000 and above) account for the majority of revenue. For the second half of 2026, we recommend expanding **Online Premium** bundles in **Nairobi** and **Mombasa**, where high-value digital demand is strongest, and introducing targeted Q3 promotions to smooth out slower months.
