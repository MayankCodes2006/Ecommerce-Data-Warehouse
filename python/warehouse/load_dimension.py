from utils.database import get_connection
from utils.logger import logger


def load_dim_customer(df):

    connection = get_connection()

    cursor = connection.cursor()


    for index,row in df.iterrows():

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
        "dim_customer loaded successfully"
    )