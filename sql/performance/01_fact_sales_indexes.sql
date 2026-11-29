CREATE NONCLUSTERED INDEX IX_FactSales_OrderID

ON warehouse.FactSales(order_id);

CREATE NONCLUSTERED INDEX IX_FactSales_CustomerKey

ON warehouse.FactSales(CustomerKey);

CREATE NONCLUSTERED INDEX IX_FactSales_ProductKey

ON warehouse.FactSales(ProductKey);

CREATE NONCLUSTERED INDEX IX_DimCustomer_State

ON warehouse.DimCustomer(customer_state);


CREATE NONCLUSTERED INDEX IX_DimProduct_Category

ON warehouse.DimProduct(product_category_name);

