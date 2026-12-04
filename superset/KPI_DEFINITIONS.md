\# AtmoSync Dashboard – KPI Definitions



\## 1. Overview



The AtmoSync Overview Dashboard provides a visual summary of product data stored in the ATMOSYNC\_MASTER dataset. It helps users understand the distribution of products across brands and the overall number of records available for analysis.



\## 2. Brand Distribution



\### KPI Name

Brand Distribution



\### Description

This chart represents the distribution of products across different brands in the ATMOSYNC\_MASTER dataset.



\### Calculation Logic

The product records are grouped by brand. The number of records belonging to each brand is counted to represent its distribution.



\### Purpose

\- Identify brands represented in the dataset.

\- Understand the distribution of product records among brands.

\- Support exploratory analysis of product data.



\### Interpretation

A higher count indicates that more product records are associated with a particular brand in the dataset.



\## 3. Total Count



\### KPI Name

Total Count



\### Description

This KPI displays the total number of records available in the ATMOSYNC\_MASTER dataset.



\### Calculation Logic

The total count is calculated by counting the records present in the dataset.



\### Purpose

\- Understand the overall dataset size.

\- Verify the availability of product records.

\- Provide a summary metric for the dashboard.



\### Interpretation

The displayed count represents the number of records included in the dataset at the time of analysis.



\## 4. Data Source



\- Dataset: ATMOSYNC\_MASTER

\- Database: SNOWFLAKE\_LEARNING\_DB

\- Schema: PUBLIC

\- Visualization Tool: Apache Superset 6.0.0



\## 5. Validation Notes



The dashboard charts were imported into Apache Superset and visually verified. The Total Count visualization displayed 50 records during the validation process.



These KPI definitions document the purpose and interpretation of the dashboard visualizations.



