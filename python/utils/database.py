import pyodbc

from config.config import (
    DB_SERVER,
    DB_NAME,
    DB_DRIVER
)


def get_connection():

    connection_string = (
        f"Driver={{{DB_DRIVER}}};"
        f"Server={DB_SERVER};"
        f"Database={DB_NAME};"
        "Trusted_Connection=yes;"
    )

    return pyodbc.connect(connection_string)