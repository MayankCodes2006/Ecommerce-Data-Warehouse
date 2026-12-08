from utils.database import get_connection
from utils.logger import logger



def update_customer_dimension(df):

    connection = get_connection()
    cursor = connection.cursor()


    try:

        logger.info(
            "Starting SCD Type 1 update"
        )


        # Load only changed records

        cursor.execute(
            """
            SELECT
                customer_id,
                customer_city,
                customer_state
            FROM dbo.dim_customer
            """
        )


        existing = {
            row[0]: (row[1], row[2])
            for row in cursor.fetchall()
        }


        updates = []


        for _, row in df.iterrows():

            customer_id = row.customer_id


            if customer_id in existing:


                old_city, old_state = existing[customer_id]


                if (
                    old_city != row.customer_city
                    or
                    old_state != row.customer_state
                ):

                    updates.append(
                        (
                            row.customer_city,
                            row.customer_state,
                            customer_id
                        )
                    )


        logger.info(
            f"Changed customers found: {len(updates)}"
        )


        if len(updates) == 0:

            logger.info(
                "No SCD Type 1 updates required"
            )

            return 0



        update_query = """

        UPDATE dbo.dim_customer

        SET
            customer_city = ?,
            customer_state = ?

        WHERE customer_id = ?

        """


        cursor.fast_executemany = True


        cursor.executemany(
            update_query,
            updates
        )


        connection.commit()


        logger.info(
            f"{len(updates)} customers updated"
        )


        return len(updates)



    except Exception as e:


        connection.rollback()

        logger.error(
            f"SCD Type 1 failed: {e}"
        )

        raise



    finally:

        cursor.close()
        connection.close()