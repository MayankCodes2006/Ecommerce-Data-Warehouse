import pyodbc


def get_connection():

    server = "LAPTOP-G2GQ31I2\\SQLEXPRESS"
    database = "EcommerceDW"


    connection = pyodbc.connect(
        f"""
        DRIVER={{SQL Server}};
        SERVER={server};
        DATABASE={database};
        Trusted_Connection=yes;
        """
    )

    return connection