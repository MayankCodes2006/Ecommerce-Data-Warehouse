import pandas as pd


def clean_products(df):

    # Remove duplicates
    df = df.drop_duplicates()


    # Handle missing category
    df["product_category_name"] = (
        df["product_category_name"]
        .fillna("Unknown")
    )


    # Numeric columns
    numeric_columns = [

        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"

    ]


    for col in numeric_columns:

        df[col] = (
            pd.to_numeric(
                df[col],
                errors="coerce"
            )
            .fillna(0)
        )


    return df