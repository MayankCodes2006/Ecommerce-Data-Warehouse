USE EcommerceDW;
GO


CREATE TABLE warehouse.FactSales
(
    SalesKey INT IDENTITY(1,1) PRIMARY KEY,

    order_id NVARCHAR(50),

    CustomerKey INT,

    ProductKey INT,

    SellerKey INT,

    price DECIMAL(10,2),

    freight_value DECIMAL(10,2),

    TotalAmount DECIMAL(10,2)
);