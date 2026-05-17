# Customer Churn Risk Analysis

Data analysis project that identifies customer churn risk patterns from subscription behavior, support requests, and usage activity.

## Why it matters

Churn analysis helps companies protect revenue and improve customer experience before users leave. This project turns raw customer signals into practical retention segments.

## Features

- calculates churn rate by plan
- creates a simple risk score
- ranks customers who need retention action
- exports a clean CSV report

## Run

```bash
pip install -r requirements.txt
python src/analyze.py
```

Outputs are written to `outputs/`.
