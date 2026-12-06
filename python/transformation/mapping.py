from utils.logger import logger



def map_customer_key(
        orders,
        customer_keys
):


    orders = orders.merge(
        customer_keys,
        on="customer_id",
        how="left"
    )


    missing_keys = (
        orders["customer_key"]
        .isna()
        .sum()
    )


    if missing_keys > 0:

        logger.warning(
            f"{missing_keys} orders have missing customer keys"
        )


    else:

        logger.info(
            "All customer keys mapped successfully"
        )


    return orders