from utils.database import get_connection
from utils.logger import logger

import pandas as pd



def get_customer_keys():

    connection = get_connection()


    query = """
    SELECT
        customer_key,
        customer_id
    FROM dbo.dim_customer
    """


    customer_keys = pd.read_sql(
        query,
        connection
    )


    connection.close()


    logger.info(
        f"Fetched {len(customer_keys)} customer keys"
    )


    return customer_keys