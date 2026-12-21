# Market Intelligence A - Prepared Project Folder

This folder is organized for the project investigation. The original CSV files from the uploaded GitHub repository are preserved unchanged in `data/`.

## Folder structure

```text
Market-Intelligence-A/
├── data/                         # Original CSV files from GitHub ZIP
├── analysis/
│   └── price_analysis.py         # Reproducible analysis script
├── outputs/
│   ├── tables/                   # Data audit and verified price tables
│   └── figures/                  # Charts generated from verified REAL rows
├── assets/                       # Images supplied in repository
├── reference/
│   └── Market Intelligence A.pdf # PDF supplied in repository
├── report.md                     # Updated research report
└── README.md
```

## Important data-quality note

The repository contains 8 CSV files and 1,124 records:
- 14 records are marked `REAL` in the Kalimati price snapshot dated 20 December 2026.
- 1,110 records in the other seven datasets are marked `SYNTHETIC`.

The synthetic records are retained as supplied for demonstration/testing. They are **not real farmer interviews, observed transactions, actual transport receipts, or measured post-harvest losses**. The report and graphs use only the 14 REAL rows for empirical market-price findings.

## Run the analysis

Install Python packages if needed:

```bash
pip install pandas matplotlib
```

From the project root, run:

```bash
python analysis/price_analysis.py
```

The script regenerates the audit tables and figures under `outputs/`.

## Source

The real-price CSV records this source URL and retrieval timestamp:
https://kalimatimarket.gov.np/price

The market snapshot date is 20 December 2026. It is one day's wholesale data, not a time series and not farm-gate or retail data.

## GitHub note

Keep the original `data/` files unchanged. Commit the analysis, outputs and report separately if your group uses separate branches.
