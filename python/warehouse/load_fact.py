from utils.database import get_connection
from utils.logger import logger


def load_fact_orders(df, batch_size=5000):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        insert_query = """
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
        """

        data = [

            (
                row.order_id,
                row.customer_key,
                row.order_status,
                row.order_purchase_timestamp,
                row.price,
                row.freight_value
            )

            for _, row in df.iterrows()

        ]


        total_rows = len(data)

        cursor.fast_executemany = True


        for i in range(0, total_rows, batch_size):

            batch = data[i:i + batch_size]

            cursor.executemany(
                insert_query,
                batch
            )

            connection.commit()

            logger.info(
                f"Loaded {min(i + batch_size, total_rows)} / {total_rows} records"
            )


        logger.info(
            f"{total_rows} orders loaded into fact_orders"
        )

    except Exception as e:

        connection.rollback()

        logger.error(
            f"Fact table load failed: {e}"
        )

        raise

    finally:

        cursor.close()
        connection.close()