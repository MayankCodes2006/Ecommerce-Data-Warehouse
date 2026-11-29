import pandas as pd

from utils.logger import logger

from transformation.clean_customers import clean_customers
from warehouse.load_dimension import create_dim_customer


def run_pipeline():

    logger.info("Loading customers...")

    customers = pd.read_csv(
        "data/raw/olist_customers_dataset.csv"
    )

    logger.info("Cleaning customers...")

    customers = clean_customers(customers)

    logger.info("Creating customer dimension...")

    dim_customer = create_dim_customer(customers)

    logger.info(f"Rows Loaded : {len(dim_customer)}")

    return dim_customer