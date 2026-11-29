INSERT INTO warehouse.FactSales
(
order_id,
CustomerKey,
ProductKey,
SellerKey,
price,
freight_value,
TotalAmount
)

SELECT

oi.order_id,

c.CustomerKey,

p.ProductKey,

s.SellerKey,

oi.price,

oi.freight_value,

(oi.price + oi.freight_value)

FROM staging.olist_order_items_dataset oi


JOIN warehouse.DimProduct p

ON oi.product_id = p.product_id


JOIN warehouse.DimSeller s

ON oi.seller_id = s.seller_id


JOIN transform.Orders o

ON oi.order_id = o.order_id


JOIN warehouse.DimCustomer c

ON o.customer_id = c.customer_id;