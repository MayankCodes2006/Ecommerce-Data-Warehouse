CREATE VIEW warehouse.vw_CustomerSummary
AS

SELECT

c.customer_state,

COUNT(DISTINCT c.CustomerKey) AS TotalCustomers,

COUNT(f.order_id) AS TotalOrders,

SUM(f.TotalAmount) AS Revenue

FROM warehouse.DimCustomer c

LEFT JOIN warehouse.FactSales f

ON c.CustomerKey=f.CustomerKey

GROUP BY

c.customer_state;
GO