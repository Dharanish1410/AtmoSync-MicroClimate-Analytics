# AtmoSync – SQL Analysis Guide

## 1. Introduction
This document explains the 12 SQL analysis queries created for the AtmoSync project using Snowflake.

## 2. Purpose of SQL Analysis
The queries help analyze product information, component costs, resale market performance, warranty claims, and repair expenses.

## 3. Query-wise Explanation

1. **Category-wise Product Analysis:** Counts products in each category and calculates average product price.

2. **Brand-wise Product Analysis:** Compares different brands based on product count and average price.

3. **Top 10 Products by Component Cost:** Identifies products with the highest total component costs.

4. **Top 10 Resale Listings:** Finds products with the highest resale prices.

5. **Warranty Claim Distribution:** Shows the number of warranty records under each claim status.

6. **Repair Cost by Claim Status:** Calculates average and total repair costs for each warranty claim status.

7. **Original Price vs Resale Price:** Compares original product prices with average resale prices.

8. **Brand-wise Resale Analysis:** Compares brands based on resale listing count and average resale price.

9. **Overall Product Price Summary:** Calculates total products, average price, minimum price, and maximum price.

10. **Overall Component Cost Summary:** Summarizes component records and their costs.

11. **Overall Resale Market Summary:** Analyzes total resale listings and resale values.

12. **Overall Warranty Summary:** Summarizes warranty records and repair costs.

## 4. SQL Concepts Used
- SELECT and FROM
- WHERE and GROUP BY
- ORDER BY
- COUNT(), SUM(), AVG(), MIN