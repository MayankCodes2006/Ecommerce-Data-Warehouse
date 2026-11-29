import pyodbc

def get_connection():
    connection_string = (
        "Driver={SQL Server};"
        "Server=LAPTOP-G2GQ31I2\\SQLEXPRESS;"
        "Database=EcommerceDW;"
        "Trusted_Connection=yes;"
    )
    return pyodbc.connect(connection_string)