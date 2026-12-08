from utils.database import get_connection
from utils.logger import logger


def load_new_customers(df):

    connection = get_connection()
    cursor = connection.cursor()

    inserted = 0

    for _, row in df.iterrows():

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM dbo.dim_customer
            WHERE customer_id = ?
            """,
            row.customer_id
        )

        exists = cursor.fetchone()[0]

        if exists == 0:

            cursor.execute(
                """
                INSERT INTO dbo.dim_customer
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

            inserted += 1

    connection.commit()

    cursor.close()
    connection.close()

    logger.info(
        f"{inserted} new customers inserted"
    )