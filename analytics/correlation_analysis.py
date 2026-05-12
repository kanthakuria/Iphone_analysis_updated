import pandas as pd


def get_correlation_matrix(df):

    numeric_df = df.select_dtypes(
        include=['int64', 'float64']
    )

    correlation_matrix = numeric_df.corr()

    return correlation_matrix