CREATE OR REPLACE TABLE `project-10fcf199-f69f-4713-87c.raw.weather_readings`
OPTIONS (description = 'Sample hourly weather readings for AtmoSync') AS
SELECT
  TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL (10 - i) HOUR) AS timestamp,
  ROUND(28.5 + (i * 0.4), 2) AS temperature,
  ROUND(72.0 - (i * 0.8), 2) AS humidity
FROM UNNEST(GENERATE_ARRAY(0, 9)) AS i;
