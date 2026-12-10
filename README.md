# ai-engineer-journey

My journey from Senior BI Developer to AI Engineer — learning Python, ML and LLMs, week by week, with portfolio projects.

## Week 1 — Python and Git

The `week-01/clean_data.py` script cleans a dirty sales file (`week-01/data/raw/sales.csv`):
it removes duplicates, normalises categories and date formats, handles missing data and saves a clean file to `week-01/data/clean/sales_clean.csv`, along with a short report in the terminal.

## How to run

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS / Linux: source venv/bin/activate
pip install pandas
python week-01/clean_data.py
```

Requirements: Python 3.12+.

## Structure

```
ai-engineer-journey/
├── README.md
├── .gitignore
└── week-01/
    ├── clean_data.py
    └── data/
        ├── raw/sales.csv
        └── clean/sales_clean.csv   # created when you run the script
```

## What I did in week 1

- [ ] Python, venv and pandas work
- [ ] Repository on GitHub, first commits
- [ ] `clean_data.py` works end to end
