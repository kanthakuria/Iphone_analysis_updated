from prophet import Prophet
import pandas as pd


def run_prophet_forecast(model_df):

    prophet_df = pd.DataFrame()

    prophet_df['ds'] = pd.date_range(
        start='2020-01-01',
        periods=len(model_df),
        freq='M'
    )

    prophet_df['y'] = model_df['units_sold'].values

    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False
    )

    model.fit(prophet_df)

    future = model.make_future_dataframe(
        periods=12,
        freq='M'
    )

    forecast = model.predict(future)

    return forecast