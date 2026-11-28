# AtmoSync Project — Analytics & Dashboard Validation Summary

## 1. Snowflake Analytical SQL Validation (Queries 1–12)
- Executed and verified 12 analytical SQL queries across `PRODUCTS`, `COMPONENTS`, `RESALE_MARKET`, and `WARRANTY` in `SNOWFLAKE_LEARNING_DB.PUBLIC` (`SNOWFLAKE_LEARNING_WH`).
- **Products:** 50 total records (Avg Price: 94,577.5 INR; Min: 37,245 INR; Max: 149,553 INR; Brand breakdown: Lenovo 15, Dell 10, Apple 10, Acer 9, HP 6).
- **Components:** 318 records (Total Cost: 2,236,970 INR; Avg Cost: 7,034.5 INR; Max: 21,767 INR).
- **Resale Market:** 50 listings (Total Value: 2,687,372 INR; Avg Price: 53,747.44 INR; Min: 15,430 INR; Max: 113,029 INR).
- **Warranty:** 93 claims (Pending: 35, Approved: 31, Rejected: 27; Total Repair Cost: 613,911 INR; Avg: 6,601.19 INR; Min: 1,032 INR; Max: 21,964 INR).

## 2. Apache Superset & Telemetry Pipeline Check
- Verified **AtmoSync Overview Dashboard** charts and tooltips:
  - **Telemetry Events Over Time:** `2026-11-27` (8 total: NORMAL 6, ALERT 1, WARNING 1) and `2026-11-28` (287 total: NORMAL 163, ALERT 124).
  - **Micro-Climate Drift:** `AVG(HUMIDITY_PERCENT)` and `AVG(TEMPERATURE_C)` rendered cleanly with no errors.
  - **Spoilage Risk & Status Breakdown:** Status distribution rendered cleanly.
- Stopped Kafka consumer (`consumer.py`) and brought down Docker Compose services cleanly (`3/3` down).

## 3. Next Steps
- Share final status update with collaborator (Aradhya) and push commit/documentation.
- Optional: Publish draft Superset dashboard or add extra metrics once reviewed.