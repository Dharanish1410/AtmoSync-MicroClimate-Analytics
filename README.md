# AtmoSync - Micro-Climate Arbitrage Analytics

## 📌 Project Overview

AtmoSync is a Data Analytics project designed to monitor micro-climate conditions during commodity transportation and identify potential spoilage risks.

## 🎯 Problem Statement

Traditional supply chain monitoring systems often fail to detect hyperlocal temperature and humidity changes during transportation. These changes can affect commodity quality and lead to financial losses.

## 🚀 Objectives

- Monitor temperature, humidity, and vibration in real time.
- Analyze commodity spoilage risks across transit routes.
- Identify hyperlocal micro-climate drift early.
- Generate actionable business insights from warehouse analytics.
- Recommend suitable alternative markets for spoilage arbitrage.

---

## 🏗️ System Architecture

`[Source Data / Sensors] -> [Apache Kafka] -> [Snowflake] -> [dbt Transformation & Tests] -> [Apache Superset BI]`

1. **Ingestion Layer (Apache Kafka):** Collects real-time container micro-climate telemetry, including timestamp, container ID, commodity, temperature, humidity, vibration, and status.
2. **Data Warehouse (Snowflake):** Stores raw incoming telemetry events in `SNOWFLAKE_LEARNING_DB.PUBLIC.RAW_IOT_TELEMETRY` and analytical models in `ATMOSYNC_MASTER`.
3. **Transformation & Quality (dbt):** Uses four staging models (`stg_products`, `stg_components`, `stg_resale_market`, `stg_warranty`) to clean and transform datasets. Seven schema tests have successfully passed.
4. **Visualization Layer (Apache Superset):** Provides the AtmoSync Overview Dashboard for monitoring telemetry events, temperature, humidity, and spoilage risk indicators.

## 📈 Apache Superset Overview Dashboard

The AtmoSync Overview Dashboard connects directly to Snowflake (`SNOWFLAKE_LEARNING_DB.PUBLIC.ATMOSYNC_MASTER`) to deliver real-time visibility into container micro-climate conditions and inventory health:
- **KPI Verification:** Validated exact record parity between Snowflake and Apache Superset (`Atmosync Total Count: 50` active product records and `Atmosync Brand Distribution`).
- **Real-Time Drift Monitoring:** Tracks daily telemetry events (`NORMAL`, `WARNING`, `ALERT`) alongside temperature (°C) and humidity (%) trends to flag early spoilage risks.
- **Arbitrage Decision Support:** Highlights at-risk transit shipments so logistics teams can trigger timely rerouting to alternative resale markets.

## 📂 Repository Structure

1. `data/` — Sample datasets, cleaned CSVs, and reference parameters.
2. `dbt/` — `dbt` project configuration, four staging models, and schema tests.
3. `docs/` — Project documentation and dashboard visual assets.
4. `kafka/` — Python IoT telemetry simulator and Kafka producer/consumer scripts.
5. `sql/` — Snowflake DDL (`ATMOSYNC_MASTER.sql`) and analytical SQL queries (`spoilage_arbitrage.sql`).
6. `superset/` — Dashboard configurations and exports.
7. `atmosync_analysis.ipynb` — Exploratory data analysis notebook.
8. `README.md` — Project overview, architecture, and documentation.

## 🔧 Deployment & End-to-End Validation Runbook

### 1. Architecture & Execution Flow
1. **IoT Telemetry Ingestion (Apache Kafka & Python):**
   - Producer streams container micro-climate readings (`TEMPERATURE_C`, `HUMIDITY_PERCENT`, `VIBRATION_G`, `STATUS`) to Kafka topic.
   - Consumer loads validated records into `SNOWFLAKE_LEARNING_DB.PUBLIC.RAW_IOT_TELEMETRY`.
2. **Warehouse Modeling & Data Quality (`dbt` + Snowflake):**
   - Staging models (`stg_products`, `stg_components`, `stg_resale_market`, `stg_warranty`) standardize raw sources.
   - Run `dbt test` to verify all `7/7` schema assertions (`unique`, `not_null`, accepted values) pass with zero errors.
3. **Spoilage Arbitrage & Parity Queries (`sql/spoilage_arbitrage.sql`):**
   - Evaluates container threshold drift (`NORMAL`, `WARNING`, `ALERT`) and cross-checks secondary market resale benchmarks (`RESALE_MARKET`).
4. **BI Visualization (Apache Superset):**
   - Connected to `SNOWFLAKE_LEARNING_DB.PUBLIC.ATMOSYNC_MASTER` (`50` verified active product records).
   - Validates `Atmosync Brand Distribution` and `Atmosync Total Count: 50` dashboard KPIs.

### 2. Quick Parity Verification Commands
- **dbt Quality Check:** `dbt run && dbt test`
- **Snowflake Master Grain Check:** `SELECT COUNT(*) FROM SNOWFLAKE_LEARNING_DB.PUBLIC.ATMOSYNC_MASTER;` (Expected: `50`)

### 3. Key Engineering Takeaways
- **Raw vs. Analytical Isolation:** Separating streaming ingestion (`RAW_IOT_TELEMETRY`) from modeled warehouse tables (`ATMOSYNC_MASTER`) prevented upstream telemetry spikes from impacting Superset dashboard performance.
- **Automated Schema Guardrails:** Enforcing `7/7` `dbt` schema tests (`unique`, `not_null`, accepted values) caught null and duplicate anomalies prior to BI refresh.
- **End-to-End Parity Verification:** Cross-validating SQL record counts against Superset KPIs guaranteed zero discrepancy between warehouse analytics and executive reporting.

## 📋 Review & Progress Notes (Weeks 1–4)

1. **Portal Submissions (`ITS/DA/1751`):** Weeks 1–4 internship progress write-ups submitted and verified.
2. **Ingestion & Warehouse Setup:** Apache Kafka telemetry ingestion into `SNOWFLAKE_LEARNING_DB.PUBLIC.RAW_IOT_TELEMETRY` and analytical table `ATMOSYNC_MASTER` verified.
3. **Data Transformation & Quality (`dbt`):** Four staging models (`Products`, `Components`, `Resale Market`, `Warranty`) developed and validated with seven passing schema tests (zero errors).
4. **BI & Dashboard Verification:** Local Docker/Superset Overview Dashboard imported and validated against Snowflake KPIs (`Atmosync Brand Distribution` and `Atmosync Total Count: 50`).
5. **End-to-End Sign-Off (Dec 7):** Finalized documentation cleanup, repository asset structure, and full pipeline parity checks ahead of the Dec 10 project wrap-up.
6. **Final Project Wrap-Up & Team Sign-Off (Dec 10):** Completed end-to-end pipeline freeze across Apache Kafka, Snowflake (`RAW_IOT_TELEMETRY` & `ATMOSYNC_MASTER`), `dbt` (`7/7` schema tests passing), SQL arbitrage validation, and Apache Superset BI (`50` verified active product records) with full team sign-off (Dharanish B, Aarif, and Aradhya).
7. **20-Day Commit Milestone & Engineering Takeaways (Dec 12):** Documented production engineering takeaways and completed the `20/20` continuous commit streak for the Weeks 1–4 progress review.

## 📊 Dashboard KPIs

- **Telemetry Events Over Time:** Tracks daily `NORMAL`, `ALERT`, and `WARNING` telemetry counts across container shipments.
- **Micro-Climate Drift (Temperature vs. Humidity):** Monitors average humidity (%) and temperature (°C) shifts to flag early environmental drift.
- **Spoilage Risk & Status Breakdown:** Summarizes container health distribution (`NORMAL` vs. `ALERT`/`WARNING`) to support timely reroute and arbitrage decisions.
- **Inventory & Brand Distribution:** Tracks active product records (`50` verified items) across categories and brands in `ATMOSYNC_MASTER`.

## 🛠️ Technologies Used

- Python
- SQL
- Snowflake
- dbt
- Apache Kafka
- Apache Superset
- GitHub

---

*Project: AtmoSync - Micro-Climate Arbitrage Analytics | Focus Area: Data Analytics, Pipeline Engineering & Data Quality Validation*
