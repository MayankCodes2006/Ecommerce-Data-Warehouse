CREATE VIEW warehouse.vw_ProductSummary
AS

SELECT

p.product_category_name,

COUNT(f.order_id) AS Orders,

SUM(f.TotalAmount) AS Revenue

FROM warehouse.DimProduct p

LEFT JOIN warehouse.FactSales f

ON p.ProductKey=f.ProductKey

GROUP BY

p.product_category_name;
GO