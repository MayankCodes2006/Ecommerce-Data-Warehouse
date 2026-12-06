from utils.database import get_connection
from utils.logger import logger



def load_fact_orders(df):

    connection = get_connection()

    cursor = connection.cursor()


    for _, row in df.iterrows():


        cursor.execute(
            """

            INSERT INTO dbo.fact_orders

            (
                order_id,
                customer_key,
                order_status,
                order_purchase_timestamp,
                price,
                freight_value
            )

            VALUES (?,?,?,?,?,?)

            """,

            row.order_id,
            row.customer_key,
            row.order_status,
            row.order_purchase_timestamp,
            row.price,
            row.freight_value

        )


    connection.commit()


    cursor.close()

    connection.close()


    logger.info(
        f"{len(df)} orders loaded into fact_orders"
    )