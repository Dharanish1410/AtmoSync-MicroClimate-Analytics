CREATE OR REPLACE VIEW `project-10fcf199-f69f-4713-87c.staging.stg_weather_readings` AS
SELECT
  TIMESTAMP_TRUNC(timestamp, HOUR) AS hour_ts,
  temperature,
  humidity
FROM `project-10fcf199-f69f-4713-87c.raw.weather_readings`;
