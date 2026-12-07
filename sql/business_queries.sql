-- Data Quality Checks -
-- Duplicate Customers

SELECT
    customer_id,
    COUNT(*) AS total
FROM dbo.dim_customer
GROUP BY customer_id
HAVING COUNT(*) > 1;


-- Duplicate Products

SELECT
    product_id,
    COUNT(*) AS total
FROM dbo.dim_product
GROUP BY product_id
HAVING COUNT(*) > 1;


-- Duplicate Orders

SELECT
    order_id,
    COUNT(*) AS total
FROM dbo.fact_orders
GROUP BY order_id
HAVING COUNT(*) > 1;


-- Basic Business Queries -
-- Total Revenue

SELECT
    SUM(price) AS TotalRevenue
FROM dbo.fact_orders;

-- Total Freight Cost 

SELECT
    SUM(freight_value) AS TotalFreight
FROM dbo.fact_orders;

-- Number of Orders

SELECT
    COUNT(*) AS TotalOrders
FROM dbo.fact_orders;

-- Average Order Value

SELECT
    AVG(price) AS AverageOrderValue
FROM dbo.fact_orders;


-- Customer Analytics - 
-- Top 10 customers by number of orders:

SELECT TOP 10
    customer_key,
    COUNT(*) AS TotalOrders
FROM dbo.fact_orders
GROUP BY customer_key
ORDER BY TotalOrders DESC;

-- Order Status Summary

SELECT
    order_status,
    COUNT(*) AS TotalOrders
FROM dbo.fact_orders
GROUP BY order_status
ORDER BY TotalOrders DESC;

-- Monthly Order Trend 

SELECT
    YEAR(order_purchase_timestamp) AS OrderYear,
    MONTH(order_purchase_timestamp) AS OrderMonth,
    COUNT(*) AS TotalOrders
FROM dbo.fact_orders
GROUP BY
    YEAR(order_purchase_timestamp),
    MONTH(order_purchase_timestamp)
ORDER BY
    OrderYear,
    OrderMonth;

-- Create Analytics View 

CREATE VIEW vw_order_summary AS
SELECT
    customer_key,
    COUNT(*) AS TotalOrders,
    SUM(price) AS TotalRevenue,
    SUM(freight_value) AS TotalFreight
FROM dbo.fact_orders
GROUP BY customer_key;