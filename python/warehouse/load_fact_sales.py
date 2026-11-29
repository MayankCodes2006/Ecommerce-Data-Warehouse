import pandas as pd


def create_fact_sales(order_items):

    fact_sales = order_items[
        [
            "order_id",
            "product_id",
            "seller_id",
            "price",
            "freight_value"
        ]
    ]

    fact_sales["total_amount"] = (
        fact_sales["price"]
        +
        fact_sales["freight_value"]
    )

    return fact_sales



order_items = pd.read_csv(
    "data/raw/olist_order_items_dataset.csv"
)


fact_sales = create_fact_sales(order_items)


print(fact_sales.head())