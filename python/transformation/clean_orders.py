def clean_orders(df):

    df = df.drop_duplicates()


    df["order_status"] = (
        df["order_status"]
        .fillna("Unknown")
    )


    return df