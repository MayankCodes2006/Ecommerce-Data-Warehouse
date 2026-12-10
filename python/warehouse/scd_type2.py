from datetime import datetime

import pandas as pd

from utils.database import get_connection
from utils.logger import logger



def process_customer_scd_type2(df):

    connection = get_connection()
    cursor = connection.cursor()


    expired = 0
    inserted = 0


    try:

        logger.info(
            "Starting SCD Type 2 processing"
        )


        # Load current dimension once

        existing = pd.read_sql(
            """
            SELECT
                customer_id,
                customer_unique_id,
                customer_zip_code_prefix,
                customer_city,
                customer_state
            FROM dbo.dim_customer
            WHERE is_current = 1
            """,
            connection
        )


        merged = df.merge(
            existing,
            on="customer_id",
            suffixes=("_new", "_old")
        )


        changed = merged[

            (merged.customer_city_new != merged.customer_city_old)
            |
            (merged.customer_state_new != merged.customer_state_old)

        ]


        logger.info(
            f"Changed customers found: {len(changed)}"
        )


        if len(changed) == 0:

            logger.info(
                "No SCD Type 2 changes detected"
            )

            return 0



        now = datetime.now()



        # Expire old records

        for customer_id in changed.customer_id:

            cursor.execute(
                """
                UPDATE dbo.dim_customer
                SET
                    end_date = ?,
                    is_current = 0
                WHERE customer_id = ?
                AND is_current = 1
                """,

                now,
                customer_id
            )

            expired += cursor.rowcount



        # Insert new versions

        insert_query = """

        INSERT INTO dbo.dim_customer
        (
            customer_id,
            customer_unique_id,
            customer_zip_code_prefix,
            customer_city,
            customer_state,
            effective_date,
            end_date,
            is_current
        )

        VALUES (?,?,?,?,?,?,?,?)

        """


        data = []


        for _, row in changed.iterrows():

            data.append(

                (
                    row.customer_id,
                    row.customer_unique_id_new,
                    row.customer_zip_code_prefix_new,
                    row.customer_city_new,
                    row.customer_state_new,
                    now,
                    None,
                    1
                )

            )


        cursor.fast_executemany = True


        cursor.executemany(
            insert_query,
            data
        )


        inserted = len(data)


        connection.commit()


        logger.info(
            f"SCD Type 2 Complete | Expired: {expired} | Inserted: {inserted}"
        )


        return inserted



    except Exception as e:


        connection.rollback()

        logger.error(
            f"SCD Type 2 failed: {e}"
        )

        raise



    finally:

        cursor.close()
        connection.close()