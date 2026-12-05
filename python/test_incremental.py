import pandas as pd

from incremental.incremental_load import get_new_records


df = pd.DataFrame(
    {
        "customer_id":[1,2,3,4]
    }
)


existing_ids=[1,3]


result = get_new_records(
    df,
    existing_ids,
    "customer_id"
)


print(result)