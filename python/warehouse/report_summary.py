import pandas as pd

fact = pd.read_csv("data/raw/olist_order_items_dataset.csv")

summary = (
    fact.groupby("order_id")
        .agg(
            TotalRevenue=("price", "sum"),
            TotalFreight=("freight_value", "sum")
        )
        .reset_index()
)

print(summary.head())