# Market Intelligence A
## Understanding and Reducing Price Losses for Hill Vegetable Farmers in Nepal

**Case focus:** Dhading-to-Kathmandu vegetable supply chain  
**Main crop:** Tomato  
**Market reference:** Kalimati Fruits and Vegetable Market, Kathmandu  
**Dataset basis:** GitHub repository ZIP supplied by the project group  
**Analysis date:** 21 December 2026

---

## 1. Executive summary

This project examines how market information, price differences, transport, handling and post-harvest losses may affect hill vegetable farmers. The supplied repository contains eight CSV files with 1,124 records. A provenance check found **14 records explicitly marked REAL** in the Kalimati market snapshot dated 20 December 2026, and **1,110 records marked SYNTHETIC** in the other seven datasets.

The 14 real records provide a one-day wholesale price snapshot for tomatoes, cucumber, French bean, cauliflower and cabbage. They do not provide current Dhading farm-gate prices, retail prices, farmer interviews, or observed shipment costs. Therefore, this report uses the real market snapshot for factual price analysis and treats the synthetic records only as sample data for demonstrating the intended analysis structure.

## 2. Problem statement

Hill vegetable farmers may receive a lower price than the price later observed in an urban wholesale or retail market. The difference can be associated with transport, packaging, handling, quality grading, market intermediaries, supply and demand, and farmers' access to timely market information. The size of these effects must be measured with real, comparable records rather than assumed.

## 3. Goal and objectives

### Goal
To understand market-price differences and potential sources of price loss for hill vegetable farmers, using the Dhading-to-Kathmandu supply chain as the case context.

### Objectives
- Examine available Kalimati wholesale price information.
- Identify the data required to compare farm-gate, wholesale and retail prices.
- Describe the roles of transport, packaging, grading and post-harvest handling.
- Audit the supplied datasets for source and data-quality limitations.
- Identify evidence gaps and recommend practical next steps for further research.

## 4. Research methodology

This version is based on secondary data supplied in the repository. The original CSV files were copied unchanged into `data/`.

1. Read all eight CSV files.
2. Count rows and inspect the `data_status` field.
3. Separate records marked `REAL` from records marked `SYNTHETIC`.
4. Use only the 14 REAL market-price records for empirical price tables and graphs.
5. Retain synthetic datasets for demonstration and future testing, but do not treat them as observations.
6. Record limitations and the additional data required for a complete farm-to-market analysis.

## 5. Dataset inventory and provenance

| Dataset | Rows | Status in supplied file | Use in this report |
|---|---:|---|---|
| REAL_kalimati_wholesale_prices_2026-12-20.csv | 14 | REAL | Used for market-price findings |
| daily_wholesale_market_prices.csv | 270 | SYNTHETIC | Demonstration only |
| farmer_market_prices.csv | 60 | SYNTHETIC | Demonstration only |
| farmer_marketing_channels.csv | 100 | SYNTHETIC | Demonstration only |
| farmer_sales_records.csv | 300 | SYNTHETIC | Demonstration only |
| postharvest_quantity_losses.csv | 160 | SYNTHETIC | Demonstration only |
| produce_quality_and_grading.csv | 160 | SYNTHETIC | Demonstration only |
| transportation_marketing_costs.csv | 60 | SYNTHETIC | Demonstration only |
| **Total** | **1,124** | **14 REAL; 1,110 SYNTHETIC** | |

**Important:** The synthetic rows are not field survey results or actual transactions. They must not be used to claim that a certain percentage of Dhading farmers use a marketing channel, incur a specific transport cost, or experience a measured loss rate.

## 6. Findings from the real Kalimati snapshot

The real file records Kalimati wholesale prices on **20 December 2026**. All prices are in Nepalese rupees per kilogram.

### 6.1 Tomato prices

| Tomato type | Minimum (NPR/kg) | Maximum (NPR/kg) | Average (NPR/kg) |
|---|---:|---:|---:|
| Tomato Big (Indian) | 60.00 | 70.00 | 65.00 |
| Tomato Small (Local) | 20.00 | 30.00 | 25.00 |
| Tomato Small (Tunnel) | 35.00 | 52.00 | 43.50 |
| Tomato Small (Terai) | 30.00 | 45.00 | 35.42 |

**Observation:** In this one-day snapshot, the listed average wholesale price ranged from NPR 25.00/kg for small local tomato to NPR 65.00/kg for big Indian tomato. These are different commodity types/origins and should not be interpreted as a price change over time or as the price received by Dhading farmers.

### 6.2 Other vegetable prices in the same snapshot

The supplied real file also includes cucumber, French bean, cauliflower and cabbage varieties. See `outputs/tables/verified_kalimati_prices_2026-12-20.csv` for all 14 records and `outputs/figures/verified_all_commodity_prices_2026-12-20.png` for the chart.

### 6.3 What this snapshot can and cannot show

It can show the listed wholesale price range and average for each commodity on the recorded date. It cannot establish daily or seasonal price fluctuation, a Dhading-to-Kalimati price spread, farmer profit, retail margins, or the cause of any price difference.

## 7. Historical context from the project literature

The project README refers to the study *Price Spread of Vegetable from Farmgate to Consumers: Case Study from Dhading to Kathmandu Markets in Nepal*. It reports that tomato producers received 44.61% of the consumer price in the studied marketing channel, with a price spread of NPR 36/kg. The study is historical (2016 field survey) and must be described as historical evidence, not a current market measurement.

The README also refers to the HVAP off-season vegetable value-chain study, which reported historical post-harvest losses for several vegetables. These historical results can provide background, but they are not measured by the supplied CSV files and should not be combined with the 20 December 2026 price snapshot as if collected at the same time.

## 8. Data limitations and knowledge gaps

The supplied repository currently lacks verified, current records for:
- Dhading farm-gate tomato prices with date, location, variety and grade.
- Matched Kalimati wholesale prices for the same date and tomato grade.
- Kathmandu retail prices for the same product and date.
- Actual transport, packaging, loading, unloading and market-fee receipts.
- Observed quantities entering and leaving each supply-chain stage.
- Verified farmer sales records and marketing-channel interviews.
- Actual farmer access to market information.

The seven synthetic datasets contain plausible-looking values but are explicitly labelled SYNTHETIC. They are useful for testing code and planning future data collection only.

## 9. Recommendations for completing the investigation

1. Collect daily Kalimati prices for at least 4–8 consecutive weeks, keeping commodity variety and unit consistent.
2. Find a public source for Dhading farm-gate prices, or collect them through documented farmer interviews if primary research becomes possible.
3. Record actual shipment expenses and quantity for each consignment, including who paid each cost.
4. Record damaged and rejected quantities at each stage using the same batch identifier.
5. Keep raw files unchanged; create cleaned and analysis-ready files separately.
6. Add a `data_status` field and a source URL or citation to every dataset.
7. Do not calculate a farm-to-market margin unless farm-gate and market prices refer to comparable dates, products, grades and units.

## 10. Conclusion

The real data currently available in the repository is a useful Kalimati wholesale price snapshot, but it is not yet sufficient to quantify current price losses for Dhading farmers. The snapshot shows that tomato varieties had different listed wholesale prices on 20 December 2026. The remaining datasets are synthetic and cannot be used as empirical evidence. A defensible next stage is to collect matched, dated farm-gate, wholesale, retail, transport and loss records, then analyse them together.

## 11. Source

- Kalimati Fruits and Vegetable Market Development Board, daily price page: https://kalimatimarket.gov.np/price (source URL recorded in the supplied CSV; snapshot date 20 December 2026).
- Shrestha, R. S., Kattel, R. R., Dhakal, S. C., & Dutta, J. P. (2016). *Price Spread of Vegetable from Farmgate to Consumers: Case Study from Dhading to Kathmandu Markets in Nepal*. Nepal Agricultural Marketing Conference Proceedings.
- High Value Agriculture Project (HVAP). *Off-season Vegetable Value Chain Analysis* (historical report; see the project literature/source references).

---

## Appendix: Output files

- `outputs/tables/data_quality_audit.csv` — row counts and provenance audit for every supplied CSV.
- `outputs/tables/verified_kalimati_prices_2026-12-20.csv` — all 14 real market-price records.
- `outputs/tables/verified_tomato_prices_2026-12-20.csv` — real tomato records only.
- `outputs/tables/tomato_price_summary.csv` — concise tomato price table.
- `outputs/figures/verified_tomato_prices_2026-12-20.png` — tomato price chart.
- `outputs/figures/verified_all_commodity_prices_2026-12-20.png` — all commodity chart.
- `outputs/figures/data_provenance_audit.png` — real versus synthetic record counts.
