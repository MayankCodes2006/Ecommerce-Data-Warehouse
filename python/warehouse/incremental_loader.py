import pandas as pd

from utils.database import get_connection
from utils.logger import logger



def load_new_customers(df):

    connection = get_connection()

    cursor = connection.cursor()


    try:

        logger.info(
            "Reading existing customer IDs"
        )


        cursor.execute(
            """
            SELECT customer_id
            FROM dbo.dim_customer
            """
        )


        existing_customers = {
            row[0]
            for row in cursor.fetchall()
        }


        logger.info(
            f"Existing customers: {len(existing_customers)}"
        )



        # Filter only new customers

        new_customers = df[
            ~df["customer_id"].isin(existing_customers)
        ]



        logger.info(
            f"New customers found: {len(new_customers)}"
        )



        if len(new_customers) == 0:

            logger.info(
                "No new customers to insert"
            )

            return 0



        insert_query = """

        INSERT INTO dbo.dim_customer
        (
            customer_id,
            customer_unique_id,
            customer_zip_code_prefix,
            customer_city,
            customer_state
        )

        VALUES (?,?,?,?,?)

        """



        data = [

            (
                row.customer_id,
                row.customer_unique_id,
                row.customer_zip_code_prefix,
                row.customer_city,
                row.customer_state
            )

            for _, row in new_customers.iterrows()

        ]



        cursor.fast_executemany = True


        cursor.executemany(
            insert_query,
            data
        )


        connection.commit()



        logger.info(
            f"{len(data)} new customers inserted"
        )

        return len(data)

    except Exception as e:


        connection.rollback()

        logger.error(
            f"Incremental load failed: {e}"
        )

        raise



    finally:

        cursor.close()

        connection.close()