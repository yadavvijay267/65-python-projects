# College Major vs Salary Analysis

## What It Does
Pandas analysis from the course (notebook steps converted to a script): loads `salaries_by_college_major.csv`, inspects shape/columns, checks for and drops missing values, finds the majors with the highest/lowest starting and mid-career salaries, computes salary spread (mid-career minus starting) for lowest-risk and highest-potential majors, and averages salaries by group (STEM / Business / HASS).

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

## Requirements
Python 3.10+, pandas (see `requirements.txt`). A sample dataset is included with the course columns — Undergraduate Major, Starting Median Salary, Mid-Career Median Salary, Percent change, Group — and 18 realistic rows. To use the full original dataset, replace the CSV with the course file of the same name/columns.
