import pandas as pd

from utils.logger import logger

from transformation.clean_customers import clean_customers
from warehouse.load_dimension import create_dim_customer

from validation.data_quality import validate_dataframe
from validation.rules import CUSTOMER_REQUIRED_COLUMNS

from incremental.incremental_load import get_new_records


def run_pipeline():

    try:

        logger.info("========== ETL PIPELINE STARTED ==========")

        # =====================================
        # EXTRACT
        # =====================================

        logger.info("Extracting customer data...")

        customers = pd.read_csv(
            "data/raw/olist_customers_dataset.csv"
        )

        logger.info(
            f"Customer records extracted: {len(customers)}"
        )

        # =====================================
        # DATA QUALITY CHECK
        # =====================================

        logger.info("Running data quality checks...")

        validation_result = validate_dataframe(
            customers,
            CUSTOMER_REQUIRED_COLUMNS
        )

        logger.info(
            f"Validation Result: {validation_result}"
        )

        # =====================================
        # INCREMENTAL LOAD
        # =====================================

        logger.info("Checking for new customer records...")

        # Temporary list
        # Day 22: Fetch these IDs from SQL Server
        existing_customer_ids = []

        customers = get_new_records(
            customers,
            existing_customer_ids,
            "customer_id"
        )

        logger.info(
            f"New customer records found: {len(customers)}"
        )

        if customers.empty:

            logger.info(
                "No new customer records found."
            )

            return None

        # =====================================
        # TRANSFORM
        # =====================================

        logger.info("Cleaning customer data...")

        customers = clean_customers(
            customers
        )

        logger.info(
            f"Records after cleaning: {len(customers)}"
        )

        # =====================================
        # LOAD
        # =====================================

        logger.info("Creating customer dimension...")

        dim_customer = create_dim_customer(
            customers
        )

        logger.info(
            f"Dimension rows created: {len(dim_customer)}"
        )

        logger.info(
            "========== ETL PIPELINE COMPLETED =========="
        )

        return dim_customer

    except Exception as e:

        logger.error(
            f"ETL Pipeline Failed: {str(e)}"
        )

        raise