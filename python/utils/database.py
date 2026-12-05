import pyodbc

from config.config import (
    DB_SERVER,
    DB_NAME,
    DB_DRIVER
)

from utils.logger import logger


def get_connection():
    """
    Create and return a SQL Server database connection.
    """

    connection_string = (
        f"Driver={{{DB_DRIVER}}};"
        f"Server={DB_SERVER};"
        f"Database={DB_NAME};"
        "Trusted_Connection=yes;"
    )

    return pyodbc.connect(connection_string)


def fetch_existing_customer_ids():
    """
    Fetch all existing customer IDs from the warehouse.
    Used for Incremental ETL Loading.
    """

    conn = None

    try:

        conn = get_connection()

        cursor = conn.cursor()

        logger.info("Fetching existing customer IDs from DimCustomer...")

        cursor.execute("""
            SELECT customer_id
            FROM warehouse.DimCustomer
        """)

        rows = cursor.fetchall()

        customer_ids = [row[0] for row in rows]

        logger.info(
            f"Fetched {len(customer_ids)} existing customer IDs."
        )

        return customer_ids

    except Exception as e:

        logger.error(
            f"Error fetching customer IDs: {str(e)}"
        )

        raise

    finally:

        if conn:

            conn.close()

            logger.info("Database connection closed.")