# Onboarding KPI & SLA Monitoring (SQL)

SQL analysis of a B2B credit onboarding operation: **turnaround time**, **SLA compliance**, **control desk exceptions** and the **open backlog**. Data lives in a SQLite database. Each KPI is a plain, readable SQL file, and a small Python runner exports the results and draws the charts.

> Portfolio project built with **synthetic data** (300 fictitious onboarding cases, Sep–Nov 2026).

## Data model

| Table | Content |
| --- | --- |
| `cases` | Case ID, customer segment, analyst, received date |
| `events` | One row per stage: received, documents complete, credit approved, control desk review, activated |
| `exceptions` | Exceptions raised at the control desk, with opened and resolved timestamps |

## Queries

| File | Question it answers |
| --- | --- |
| `sql/01_turnaround_and_sla.sql` | How long does activation take, and what share meets the 72h SLA, by segment? |
| `sql/02_exceptions_by_type.sql` | Which exceptions happen most, and how long do they take to resolve? |
| `sql/03_open_backlog.sql` | Which cases are still open, at which stage, and for how long? |
| `sql/04_monthly_kpis.sql` | Monthly volume, SLA compliance and exception rate |

## Findings from the sample data

- **Enterprise customers are the SLA bottleneck:** only 42.9% are activated within 72 hours, against about 80% for SMB and mid-market (average 82.5h vs. 55h).
- **Missing documents is the top exception**, at 11% of all cases. Asking for the full document list at the start of onboarding is the quickest improvement.
- **Exception rate fell from 35.7% in October to 26.6% in November**, while SLA compliance stayed between 75% and 78%.

![Exceptions by type](outputs/exceptions_by_type.png)

![Monthly KPIs](outputs/monthly_kpis.png)

## How to run

```bash
pip install -r requirements.txt
python data/generate_events.py
cd src && python run_kpis.py
```

Results are saved as CSV files and PNG charts in `outputs/`.

## Stack

SQL (SQLite: CTEs, aggregations, `julianday` date math), Python, pandas, matplotlib.
