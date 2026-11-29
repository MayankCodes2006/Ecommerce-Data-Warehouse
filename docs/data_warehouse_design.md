# Warehouse Dimensions

## DimCustomer
Stores customer details.

## DimProduct
Stores product information.

## DimSeller
Stores seller information.

# Fact Tables

## FactSales

Purpose:
Stores sales transactions.

Measures:
- Price
- Freight
- Total Amount

Relationships:
- DimCustomer
- DimProduct
- DimSeller

## DimDate

Purpose

Provides calendar information for reporting.

Columns

- DateKey
- Month
- Quarter
- Year
- Weekday

## Reporting Layer

Views Created:

- vw_SalesSummary
- vw_CustomerSummary
- vw_ProductSummary
- vw_SellerSummary

Purpose:
These views provide simplified datasets for Power BI dashboards.