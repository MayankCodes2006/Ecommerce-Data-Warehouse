USE EcommerceDW;
GO

CREATE VIEW warehouse.vw_SalesSummary
AS

SELECT

d.YearNumber,
d.MonthNumber,
d.MonthName,

COUNT(DISTINCT f.order_id) AS TotalOrders,

SUM(f.TotalAmount) AS TotalRevenue,

AVG(f.TotalAmount) AS AverageOrderValue

FROM warehouse.FactSales f

JOIN warehouse.DimDate d
ON f.DateKey = d.DateKey

GROUP BY

d.YearNumber,
d.MonthNumber,
d.MonthName;
GO