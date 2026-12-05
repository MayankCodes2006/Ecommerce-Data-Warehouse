from utils.database import get_connection
from utils.logger import logger


def create_dim_customer(df):

    conn = get_connection()

    cursor = conn.cursor()

    inserted_rows = 0

    try:

        for _, row in df.iterrows():

            cursor.execute("""

            IF NOT EXISTS
            (

                SELECT 1

                FROM warehouse.DimCustomer

                WHERE customer_id=?

            )

            BEGIN

                INSERT INTO warehouse.DimCustomer
                (
                    customer_id,
                    customer_unique_id,
                    customer_zip_code_prefix,
                    customer_city,
                    customer_state
                )

                VALUES
                (
                    ?,?,?,?,?
                )

            END

            """,

            row["customer_id"],

            row["customer_id"],
            row["customer_unique_id"],
            row["customer_zip_code_prefix"],
            row["customer_city"],
            row["customer_state"]

            )

            inserted_rows += 1

        conn.commit()

        logger.info(
            f"Inserted {inserted_rows} customer records."
        )

    except Exception as e:

        conn.rollback()

        logger.error(
            f"Load Failed: {e}"
        )

        raise

    finally:

        conn.close()

    return inserted_rows