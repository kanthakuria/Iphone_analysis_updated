from xgboost import XGBRegressor
import pandas as pd
import numpy as np


def run_xgboost_forecast(model_df):

    df = model_df.copy()

    X = df[['month_since_launch']]

    y = df['units_sold']

    model = XGBRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=4
    )

    model.fit(X, y)

    future_months = np.arange(
        X.max()[0] + 1,
        X.max()[0] + 13
    )

    future_X = pd.DataFrame({
        'month_since_launch':
        future_months
    })

    predictions = model.predict(
        future_X
    )

    result_df = pd.DataFrame({
        'month': future_months,
        'forecast_sales': predictions
    })

    return result_df