from datetime import datetime

from utils.database import get_connection



def update_metadata():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """

        UPDATE warehouse.ETL_Metadata

        SET LastLoadDate = ?

        WHERE PipelineName='CustomerPipeline'

        """,
        datetime.now()
    )


    conn.commit()

    conn.close()