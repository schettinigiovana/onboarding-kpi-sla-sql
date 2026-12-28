"""Run every query in sql/, save the results as CSV and draw two KPI charts."""
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main():
    con = sqlite3.connect(ROOT / "data" / "onboarding.db")
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    results = {}
    for sql_file in sorted((ROOT / "sql").glob("*.sql")):
        df = pd.read_sql_query(sql_file.read_text(), con)
        df.to_csv(out / f"{sql_file.stem}.csv", index=False)
        results[sql_file.stem] = df
        print(f"\n== {sql_file.stem} ==\n{df.head(10).to_string(index=False)}")

    exc = results["02_exceptions_by_type"].sort_values("cases")
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.barh(exc["exception"].str.replace("_", " "), exc["cases"], color="#455a64")
    ax.set_xlabel("Cases")
    ax.set_title("Control desk exceptions by type")
    fig.tight_layout()
    fig.savefig(out / "exceptions_by_type.png", dpi=150)

    m = results["04_monthly_kpis"]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.plot(m["month"], m["sla_72h_pct"], marker="o", label="Activated within 72h SLA (%)", color="#2e7d32")
    ax.plot(m["month"], m["exception_rate_pct"], marker="o", label="Exception rate (%)", color="#c62828")
    ax.set_ylim(0, 100)
    ax.set_title("Monthly onboarding KPIs")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out / "monthly_kpis.png", dpi=150)


if __name__ == "__main__":
    main()
