import pandas as pd

from utils.logger import logger

from transformation.clean_customers import clean_customers
from warehouse.load_dimension import create_dim_customer


def run_pipeline():

    try:

        logger.info("========== ETL PIPELINE STARTED ==========")


        # -------------------------
        # EXTRACT
        # -------------------------

        logger.info("Extracting customer data...")

        customers = pd.read_csv(
            "data/raw/olist_customers_dataset.csv"
        )

        logger.info(
            f"Customer records extracted: {len(customers)}"
        )


        # -------------------------
        # DATA VALIDATION
        # -------------------------

        logger.info("Checking data quality...")

        if customers.empty:
            raise ValueError("Customer dataset is empty")


        missing_values = customers.isnull().sum().sum()

        logger.info(
            f"Missing values found: {missing_values}"
        )


        # -------------------------
        # TRANSFORM
        # -------------------------

        logger.info("Cleaning customer data...")

        customers = clean_customers(customers)


        logger.info(
            f"Records after cleaning: {len(customers)}"
        )


        # -------------------------
        # LOAD
        # -------------------------

        logger.info("Creating customer dimension...")

        dim_customer = create_dim_customer(customers)


        logger.info(
            f"Dimension rows created: {len(dim_customer)}"
        )


        logger.info("========== ETL PIPELINE COMPLETED ==========")


        return dim_customer


    except Exception as e:

        logger.error(
            f"ETL Pipeline Failed: {str(e)}"
        )

        raise e