import pandas as pd


def clean_customers(df):

    # Remove duplicate customers
    df = df.drop_duplicates()


    # Handle missing values

    df["customer_city"] = (
        df["customer_city"]
        .fillna("Unknown")
    )


    df["customer_state"] = (
        df["customer_state"]
        .fillna("Unknown")
    )


    return df