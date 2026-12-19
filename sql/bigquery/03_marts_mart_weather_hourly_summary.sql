CREATE OR REPLACE TABLE `project-10fcf199-f69f-4713-87c.marts.mart_weather_hourly_summary` AS
SELECT
  hour_ts,
  ROUND(AVG(temperature), 2) AS avg_temperature,
  ROUND(AVG(humidity), 2) AS avg_humidity,
  COUNT(*) AS reading_count
FROM `project-10fcf199-f69f-4713-87c.staging.stg_weather_readings`
GROUP BY hour_ts
ORDER BY hour_ts;
