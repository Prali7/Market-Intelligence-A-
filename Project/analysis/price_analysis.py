"""
Market Intelligence A - analysis script
Run from the project root:
    python analysis/price_analysis.py

Only records explicitly marked REAL are used for empirical price findings.
Rows marked SYNTHETIC are retained in data/ for demonstration/testing and are
never presented as observed farmer or market evidence.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLES = ROOT / "outputs" / "tables"
FIGURES = ROOT / "outputs" / "figures"
TABLES.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(parents=True, exist_ok=True)

audit = []
for path in sorted(DATA.glob("*.csv")):
    df = pd.read_csv(path)
    counts = df["data_status"].value_counts().to_dict() if "data_status" in df else {}
    audit.append({
        "file_name": path.name,
        "rows": len(df),
        "columns": len(df.columns),
        "real_rows": int(counts.get("REAL", 0)),
        "synthetic_rows": int(counts.get("SYNTHETIC", 0)),
        "other_or_unlabelled_rows": len(df) - int(counts.get("REAL", 0)) - int(counts.get("SYNTHETIC", 0)),
        "use_in_empirical_findings": "YES - REAL rows only" if counts.get("REAL", 0) else "NO - synthetic/illustrative only"
    })
pd.DataFrame(audit).to_csv(TABLES / "data_quality_audit.csv", index=False)

real = pd.read_csv(DATA / "REAL_kalimati_wholesale_prices_2026-12-20.csv")
real["price_range_npr"] = real["max_price_npr"] - real["min_price_npr"]
real.to_csv(TABLES / "verified_kalimati_prices_2026-12-20.csv", index=False)
tomato = real[real["commodity"].str.contains("Tomato", case=False)].copy()
tomato.to_csv(TABLES / "verified_tomato_prices_2026-12-20.csv", index=False)
tomato[["commodity", "min_price_npr", "max_price_npr", "avg_price_npr", "price_range_npr"]].to_csv(
    TABLES / "tomato_price_summary.csv", index=False
)

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(tomato["commodity"], tomato["avg_price_npr"])
ax.set_title("Kalimati Wholesale Tomato Prices - 20 December 2026")
ax.set_ylabel("Average wholesale price (NPR/kg)")
ax.set_xlabel("Tomato type")
ax.tick_params(axis="x", rotation=20)
for i, value in enumerate(tomato["avg_price_npr"]):
    ax.text(i, value + 0.8, f"{value:.2f}", ha="center", fontsize=9)
fig.tight_layout()
fig.savefig(FIGURES / "verified_tomato_prices_2026-12-20.png", dpi=180)
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 6))
ax.barh(real["commodity"], real["avg_price_npr"])
ax.set_title("Kalimati Wholesale Vegetable Prices - 20 December 2026")
ax.set_xlabel("Average wholesale price (NPR/kg)")
for i, value in enumerate(real["avg_price_npr"]):
    ax.text(value + 1, i, f"{value:.2f}", va="center", fontsize=8)
fig.tight_layout()
fig.savefig(FIGURES / "verified_all_commodity_prices_2026-12-20.png", dpi=180)
plt.close(fig)

audit_df = pd.DataFrame(audit).set_index("file_name")[["real_rows", "synthetic_rows"]]
fig, ax = plt.subplots(figsize=(9, 5))
audit_df.plot(kind="bar", ax=ax)
ax.set_title("Data Provenance Audit: Real vs Synthetic Records")
ax.set_ylabel("Number of records")
ax.set_xlabel("CSV dataset")
ax.tick_params(axis="x", rotation=35)
fig.tight_layout()
fig.savefig(FIGURES / "data_provenance_audit.png", dpi=180)
plt.close(fig)
print("Analysis completed. Check outputs/tables and outputs/figures.")
