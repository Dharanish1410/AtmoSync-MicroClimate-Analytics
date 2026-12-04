\# AtmoSync – Superset Dashboard



\## Overview

This folder contains the Apache Superset dashboard export for the AtmoSync MicroClimate Analytics project.



The dashboard provides a visual overview of the `ATMOSYNC\_MASTER` dataset stored in Snowflake.



\## Dashboard Contents

1\. \*\*AtmoSync Overview Dashboard\*\*

2\. \*\*Brand Distribution\*\* – Displays product distribution by brand.

3\. \*\*Total Count\*\* – Displays the total number of records.



\## Technology Stack

\- Apache Superset 6.0.0

\- Snowflake

\- SQLAlchemy

\- Docker



\## Dashboard Import Instructions

1\. Start Apache Superset.

2\. Open `http://localhost:8088`.

3\. Log in to Superset.

4\. Configure the Snowflake database connection separately using your authorized credentials.

5\. Navigate to Dashboards or Import Dashboard.

6\. Import `AtmoSync\_Dashboard\_Sanitized.zip`.

7\. Verify the imported dashboard and charts.



\## Important Security Note

The exported ZIP has been sanitized. Its Snowflake SQLAlchemy connection URI has been cleared to avoid sharing credentials.



Configure the Snowflake connection separately in your own Superset environment. Never commit passwords, account secrets, or private connection details to GitHub.



\## Export File

`AtmoSync\_Dashboard\_Sanitized.zip`



\## Project

AtmoSync – MicroClimate Analytics

