from utils.database import get_connection
from utils.logger import logger


def batch_insert(query, data, batch_size=5000):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.fast_executemany = True

        total_rows = len(data)

        for i in range(0, total_rows, batch_size):

            batch = data[i:i + batch_size]

            cursor.executemany(
                query,
                batch
            )

            connection.commit()

            logger.info(
                f"Loaded {min(i + batch_size, total_rows)} / {total_rows} records"
            )

    except Exception as e:

        connection.rollback()
        raise e

    finally:

        cursor.close()
        connection.close()