import pandas as pd

from utils.logger import logger

from transformation.clean_customers import clean_customers

from warehouse.load_dimension import (
    create_dim_customer,
    load_dim_customer
)

from validation.data_quality import validate_dataframe



def run_pipeline():

    try:

        logger.info("========== ETL PIPELINE STARTED ==========")


        # =========================
        # 1. EXTRACT
        # =========================

        logger.info("Reading customer raw data")

        customers = pd.read_csv(
            "data/raw/olist_customers_dataset.csv"
        )


        logger.info(
            f"Raw customer records: {len(customers)}"
        )


        # =========================
        # 2. TRANSFORM
        # =========================

        logger.info("Cleaning customer data")

        customers = clean_customers(customers)


        logger.info(
            f"Clean customer records: {len(customers)}"
        )


        # =========================
        # 3. DATA VALIDATION
        # =========================

        logger.info("Running data validation")


        required_columns = [

            "customer_id",
            "customer_unique_id",
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state"

        ]


        validate_dataframe(
            customers,
            required_columns
        )


        logger.info(
            "Data validation completed successfully"
        )


        # =========================
        # 4. CREATE DIMENSION
        # =========================

        logger.info(
            "Creating dim_customer dataframe"
        )


        dim_customer = create_dim_customer(
            customers
        )


        logger.info(
            f"dim_customer records: {len(dim_customer)}"
        )


        # =========================
        # 5. LOAD INTO WAREHOUSE
        # =========================

        logger.info(
            "Loading dim_customer into warehouse"
        )


        load_dim_customer(
            dim_customer
        )


        logger.info(
            "dim_customer load completed"
        )


        logger.info(
            "========== ETL PIPELINE COMPLETED =========="
        )


    except Exception as e:

        logger.error(
            f"ETL PIPELINE FAILED: {e}"
        )

        raise



if __name__ == "__main__":

    run_pipeline()