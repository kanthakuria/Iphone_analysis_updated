import pandas as pd


def load_data():

    df = pd.read_excel(
        "data/high_level_iphone_lifecycle_dataset.xlsx"
    )

    df['launch_date'] = pd.to_datetime(df['launch_date'])

    return df