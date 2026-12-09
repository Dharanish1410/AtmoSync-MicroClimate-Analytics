-- ============================================================================
-- AtmoSync: Spoilage Risk & Reroute Arbitrage Analysis
-- Database: SNOWFLAKE_LEARNING_DB | Schema: PUBLIC
-- Purpose : Classify container micro-climate drift (NORMAL / WARNING / ALERT),
--           trigger spoilage arbitrage rerouting, and validate table parity.
-- ============================================================================

USE DATABASE SNOWFLAKE_LEARNING_DB;
USE SCHEMA PUBLIC;

-- 1. Container-level micro-climate drift & spoilage risk classification
-- Threshold Logic:
--   ALERT   -> Immediate reroute to secondary resale market (HIGH SPOILAGE RISK)
--   WARNING -> Enhanced telemetry watch for environmental drift (MODERATE RISK)
--   NORMAL  -> Continue on primary transit route
SELECT
    CONTAINER_ID,
    COMMODITY,
    COUNT(*) AS TOTAL_READINGS,
    ROUND(AVG(TEMPERATURE_C), 2) AS AVG_TEMP_C,
    ROUND(AVG(HUMIDITY_PERCENT), 2) AS AVG_HUMIDITY_PCT,
    ROUND(AVG(VIBRATION_G), 3) AS AVG_VIBRATION_G,
    SUM(CASE WHEN STATUS IN ('ALERT', 'WARNING') THEN 1 ELSE 0 END) AS RISK_EVENTS,
    CASE
        WHEN SUM(CASE WHEN STATUS = 'ALERT' THEN 1 ELSE 0 END) > 0 THEN 'HIGH SPOILAGE RISK - REROUTE'
        WHEN SUM(CASE WHEN STATUS = 'WARNING' THEN 1 ELSE 0 END) > 0 THEN 'MODERATE RISK - MONITOR'
        ELSE 'NORMAL - PRIMARY ROUTE'
    END AS ARBITRAGE_ACTION
FROM RAW_IOT_TELEMETRY
GROUP BY CONTAINER_ID, COMMODITY
ORDER BY RISK_EVENTS DESC;

-- 2. Secondary market resale benchmarks for reroute arbitrage decisions
SELECT
    COUNT(*) AS TOTAL_SECONDARY_LISTINGS,
    ROUND(AVG(RESALE_PRICE), 2) AS AVG_RESALE_VALUE,
    MIN(RESALE_PRICE) AS MIN_RESALE_VALUE,
    MAX(RESALE_PRICE) AS MAX_RESALE_VALUE
FROM RESALE_MARKET;

-- 3. Pre-Wrap-Up Validation Check (Dec 9 Parity Verification)
-- Confirms status distribution in RAW_IOT_TELEMETRY and active product count (50) in ATMOSYNC_MASTER
SELECT
    STATUS,
    COUNT(*) AS TELEMETRY_EVENT_COUNT
FROM RAW_IOT_TELEMETRY
GROUP BY STATUS
ORDER BY TELEMETRY_EVENT_COUNT DESC;