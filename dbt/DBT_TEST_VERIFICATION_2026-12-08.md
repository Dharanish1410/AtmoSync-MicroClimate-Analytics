\# dbt Test Verification – December 8, 2026



\## Project Overview

AtmoSync – Refurbished Laptop Analytics



\## dbt Verification

\- dbt Core Version: 1.13.0-b1

\- Snowflake Adapter: 1.12.5

\- Target Environment: dev

\- Staging Models Discovered: 4

\- Total Data Tests: 7



\## Staging Models

\- stg\_products

\- stg\_components

\- stg\_resale\_market

\- stg\_warranty



\## Data Quality Test Results

\- not\_null\_stg\_components\_component\_id: PASS

\- not\_null\_stg\_products\_product\_id: PASS

\- not\_null\_stg\_resale\_market\_resale\_id: PASS

\- not\_null\_stg\_warranty\_warranty\_id: PASS

\- unique\_stg\_products\_product\_id: PASS

\- unique\_stg\_resale\_market\_resale\_id: PASS

\- unique\_stg\_warranty\_warranty\_id: PASS



\## Execution Summary

\- PASS: 7

\- WARN: 0

\- ERROR: 0

\- SKIP: 0

\- Execution Time: 23.23 seconds



\## Conclusion

All seven dbt data tests completed successfully.

Snowflake connectivity was verified during execution.

The staging model identifier checks passed without errors.

