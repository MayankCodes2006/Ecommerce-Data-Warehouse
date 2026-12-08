from utils.database import get_connection

from utils.logger import logger



def insert_etl_log(
        pipeline_name,
        load_type,
        start_time,
        end_time,
        records_processed,
        status,
        error_message
):

    try:

        connection = get_connection()

        cursor = connection.cursor()


        cursor.execute(
            """
            INSERT INTO dbo.etl_metadata
            (
                pipeline_name,
                load_type,
                start_time,
                end_time,
                records_processed,
                status,
                error_message
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            """,

            (
                pipeline_name,
                load_type,
                start_time,
                end_time,
                records_processed,
                status,
                error_message
            )

        )


        connection.commit()


        logger.info(
            "ETL metadata inserted successfully"
        )


        cursor.close()

        connection.close()



    except Exception as e:


        logger.error(
            f"ETL metadata insert failed: {e}"
        )

        raise