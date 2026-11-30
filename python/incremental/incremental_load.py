import pandas as pd


def get_new_records(df, existing_ids, id_column):

    new_df = df[
        ~df[id_column].isin(existing_ids)
    ]

    return new_df