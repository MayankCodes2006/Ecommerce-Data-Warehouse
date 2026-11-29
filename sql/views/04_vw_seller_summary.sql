CREATE VIEW warehouse.vw_SellerSummary
AS

SELECT

s.seller_state,

COUNT(f.order_id) AS Orders,

SUM(f.TotalAmount) AS Revenue

FROM warehouse.DimSeller s

LEFT JOIN warehouse.FactSales f

ON s.SellerKey=f.SellerKey

GROUP BY

s.seller_state;
GO