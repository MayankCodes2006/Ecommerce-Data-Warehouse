from utils.logger import logger
from etl_pipeline import run_pipeline

if __name__ == "__main__":

    logger.info("ETL Pipeline Started")

    run_pipeline()

    logger.info("ETL Pipeline Finished")