from utils.database import get_connection
from utils.logger import logger


# ==========================================
# CUSTOMER DIMENSION
# ==========================================

def create_dim_customer(df):

    dim_customer = df[
        [
            "customer_id",
            "customer_unique_id",
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state"
        ]
    ]

    return dim_customer


def load_dim_customer(df):

    connection = get_connection()
    cursor = connection.cursor()

    for _, row in df.iterrows():

        cursor.execute(
            """
            INSERT INTO dim_customer
            (
                customer_id,
                customer_unique_id,
                customer_zip_code_prefix,
                customer_city,
                customer_state
            )
            VALUES (?,?,?,?,?)
            """,

            row.customer_id,
            row.customer_unique_id,
            row.customer_zip_code_prefix,
            row.customer_city,
            row.customer_state
        )

    connection.commit()

    cursor.close()
    connection.close()

    logger.info(
        f"{len(df)} records inserted into dim_customer"
    )


# ==========================================
# PRODUCT DIMENSION
# ==========================================

def create_dim_product(df):

    dim_product = df[
        [
            "product_id",
            "product_category_name",
            "product_name_lenght",
            "product_description_lenght",
            "product_photos_qty",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ]

    return dim_product


def load_dim_product(df):

    connection = get_connection()
    cursor = connection.cursor()

    for _, row in df.iterrows():

        cursor.execute(
            """
            INSERT INTO dim_product
            (
                product_id,
                product_category_name,
                product_name_length,
                product_description_length,
                product_photos_qty,
                product_weight_g,
                product_length_cm,
                product_height_cm,
                product_width_cm
            )
            VALUES (?,?,?,?,?,?,?,?,?)
            """,

            row.product_id,
            row.product_category_name,
            row.product_name_lenght,
            row.product_description_lenght,
            row.product_photos_qty,
            row.product_weight_g,
            row.product_length_cm,
            row.product_height_cm,
            row.product_width_cm
        )

    connection.commit()

    cursor.close()
    connection.close()

    logger.info(
        f"{len(df)} records inserted into dim_product"
    )