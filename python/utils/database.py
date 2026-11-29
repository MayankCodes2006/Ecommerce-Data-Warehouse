import pyodbc


def get_connection():

    connection = pyodbc.connect(
        "Driver={SQL Server};"
        "Server=LAPTOP-G2GQ31I2\\SQLEXPRESS;"
        "Database=EcommerceDW;"
        "Trusted_Connection=yes;"
    )

    return connection


if __name__ == "__main__":

    conn = get_connection()

    print("Database Connected Successfully")

    conn.close()