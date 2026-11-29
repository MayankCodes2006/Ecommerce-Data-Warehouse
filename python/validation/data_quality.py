import pandas as pd

from utils.logger import logger


def check_null_values(df):

    null_count = df.isnull().sum().sum()

    logger.info(
        f"Total NULL values: {null_count}"
    )

    return null_count



def check_duplicates(df):

    duplicate_count = df.duplicated().sum()

    logger.info(
        f"Duplicate rows: {duplicate_count}"
    )

    return duplicate_count



def check_columns(df, required_columns):

    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:

        raise Exception(
            f"Missing columns: {missing_columns}"
        )

    logger.info("Required columns are present")

    return True



def validate_dataframe(df, required_columns=None):

    logger.info("Starting Data Quality Checks")


    results = {

        "rows": len(df),

        "columns": len(df.columns),

        "null_values": check_null_values(df),

        "duplicates": check_duplicates(df)

    }


    if required_columns:

        check_columns(df, required_columns)


    logger.info(
        f"Validation Result: {results}"
    )


    return results