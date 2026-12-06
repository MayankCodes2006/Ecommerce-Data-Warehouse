import pandas as pd

from utils.logger import logger

from transformation.clean_customers import clean_customers
from transformation.clean_products import clean_products


from warehouse.load_dimension import (
    create_dim_customer,
    load_dim_customer,
    create_dim_product,
    load_dim_product
)


from validation.data_quality import validate_dataframe



def run_pipeline():

    try:

        logger.info(
            "========== ETL PIPELINE STARTED =========="
        )


        # ==================================================
        # CUSTOMER ETL PIPELINE
        # ==================================================

        logger.info(
            "Reading customer raw data"
        )


        customers = pd.read_csv(
            "data/raw/olist_customers_dataset.csv"
        )


        logger.info(
            f"Raw customer records: {len(customers)}"
        )


        # Transform

        logger.info(
            "Cleaning customer data"
        )


        customers = clean_customers(
            customers
        )


        logger.info(
            f"Clean customer records: {len(customers)}"
        )



        # Validation

        logger.info(
            "Running customer validation"
        )


        customer_required_columns = [

            "customer_id",
            "customer_unique_id",
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state"

        ]


        validate_dataframe(
            customers,
            customer_required_columns
        )


        logger.info(
            "Customer validation completed"
        )



        # Create Dimension

        logger.info(
            "Creating dim_customer dataframe"
        )


        dim_customer = create_dim_customer(
            customers
        )


        logger.info(
            f"dim_customer records: {len(dim_customer)}"
        )



        # Load

        logger.info(
            "Loading dim_customer into warehouse"
        )


        load_dim_customer(
            dim_customer
        )


        logger.info(
            "dim_customer load completed"
        )



        # ==================================================
        # PRODUCT ETL PIPELINE
        # ==================================================

        logger.info(
            "Reading product raw data"
        )


        products = pd.read_csv(
            "data/raw/olist_products_dataset.csv"
        )


        logger.info(
            f"Raw product records: {len(products)}"
        )



        # Transform

        logger.info(
            "Cleaning product data"
        )


        products = clean_products(
            products
        )


        logger.info(
            f"Clean product records: {len(products)}"
        )



        # Create Dimension

        logger.info(
            "Creating dim_product dataframe"
        )


        dim_product = create_dim_product(
            products
        )


        logger.info(
            f"dim_product records: {len(dim_product)}"
        )



        # Load

        logger.info(
            "Loading dim_product into warehouse"
        )


        load_dim_product(
            dim_product
        )


        logger.info(
            "dim_product load completed"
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