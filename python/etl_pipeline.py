import pandas as pd


from utils.logger import logger


from datetime import datetime

from warehouse.etl_metadata import insert_etl_log

from warehouse.scd_type2 import process_customer_scd_type2

from transformation.clean_customers import clean_customers
from transformation.clean_products import clean_products
from transformation.clean_orders import clean_orders

from transformation.mapping import map_customer_key

from warehouse.incremental_loader import load_new_customers
from warehouse.load_dimension import (
    create_dim_customer,
    load_dim_customer,
    create_dim_product,
    load_dim_product
)

from warehouse.load_fact import load_fact_orders

from warehouse.get_dimension_keys import get_customer_keys


from validation.data_quality import validate_dataframe



def run_pipeline():

    start_time = datetime.now()
    try:

        logger.info(
            "========== ETL PIPELINE STARTED =========="
        )


        # ==========================================
        # CUSTOMER ETL
        # ==========================================

        logger.info(
            "Reading customer data"
        )


        customers = pd.read_csv(
            "data/raw/olist_customers_dataset.csv"
        )


        customers = clean_customers(
            customers
        )


        validate_dataframe(
            customers,
            [
                "customer_id",
                "customer_unique_id",
                "customer_zip_code_prefix",
                "customer_city",
                "customer_state"
            ]
        )


        dim_customer = create_dim_customer(
            customers
        )


        

        inserted = load_new_customers(dim_customer)


        logger.info(
            f"{inserted} new customers inserted"
        )


        changed = process_customer_scd_type2(dim_customer)

        logger.info(
            f"SCD Type 2 Candidates: {changed}"
        )


        # ==========================================
        # PRODUCT ETL
        # ==========================================

        logger.info(
            "Reading product data"
        )


        products = pd.read_csv(
            "data/raw/olist_products_dataset.csv"
        )


        products = clean_products(
            products
        )


        dim_product = create_dim_product(
            products
        )


        load_dim_product(
            dim_product
        )


        logger.info(
            "dim_product loaded"
        )



        # ==========================================
        # ORDER ETL
        # ==========================================


        logger.info(
            "Reading orders data"
        )


        orders = pd.read_csv(
            "data/raw/olist_orders_dataset.csv"
        )


        logger.info(
            f"Raw orders: {len(orders)}"
        )


        orders = clean_orders(
            orders
        )



        # ==========================================
        # ORDER ITEMS (PRICE + FREIGHT)
        # ==========================================


        logger.info(
            "Reading order items data"
        )


        order_items = pd.read_csv(
            "data/raw/olist_order_items_dataset.csv"
        )


        logger.info(
            f"Order items records: {len(order_items)}"
        )



        order_amount = (

            order_items

            .groupby("order_id")

            .agg(
                {
                    "price":"sum",
                    "freight_value":"sum"
                }
            )

            .reset_index()

        )



        logger.info(
            "Order amount calculated"
        )



        # ==========================================
        # CUSTOMER SURROGATE KEY MAPPING
        # ==========================================


        logger.info(
            "Fetching customer keys"
        )


        customer_keys = get_customer_keys()



        orders = map_customer_key(
            orders,
            customer_keys
        )


        logger.info(
            "Customer key mapping completed"
        )



        # ==========================================
        # MERGE ORDER AMOUNT
        # ==========================================


        orders = orders.merge(

            order_amount,

            on="order_id",

            how="left"

        )



        orders["price"] = (
            orders["price"]
            .fillna(0)
        )


        orders["freight_value"] = (
            orders["freight_value"]
            .fillna(0)
        )



        # ==========================================
        # CREATE FACT DATASET
        # ==========================================


        fact_orders = orders[

            [

                "order_id",

                "customer_key",

                "order_status",

                "order_purchase_timestamp",

                "price",

                "freight_value"

            ]

        ]



        logger.info(
            f"Fact records: {len(fact_orders)}"
        )


        logger.info(
            "Fact orders Preview"
        )

        print(fact_orders.head())



        # ==========================================
        # LOAD FACT TABLE
        # ==========================================


        load_fact_orders(
            fact_orders
        )


        logger.info(
            "fact_orders loaded"
        )



        logger.info(
            "========== ETL PIPELINE COMPLETED =========="
        )

        end_time = datetime.now()

        execution_time = end_time - start_time

        logger.info(
            f"Execution Time: {execution_time}"
        )

        logger.info(
            "Writing ETL metadata ..."
        )

        insert_etl_log(
            pipeline_name="Customer_Product_Order_ETL",
            load_type="Incremental",
            start_time=start_time,
            end_time=end_time,
            records_processed=len(fact_orders),
            status="Success",
            error_message=None
        )

        logger.info(
            "ETL metadata inserted successfully"
        )



    except Exception as e:

        logger.error(
            f"ETL PIPELINE FAILED: {e}"
        )

        end_time = datetime.now()

        execution_time = end_time - start_time

        logger.info(
            f"Execution Time before failure: {execution_time}"
        )

        insert_etl_log(
            pipeline_name="Customer_Product_Order_ETL",
            load_type="Incremental",
            start_time=start_time,
            end_time=end_time,
            records_processed=0,
            status="Failed",
            error_message=str(e)
        )

        raise




if __name__ == "__main__":

    run_pipeline()