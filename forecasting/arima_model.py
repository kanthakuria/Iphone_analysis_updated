from statsmodels.tsa.arima.model import ARIMA
import pandas as pd


def run_arima_forecast(model_df):

    sales_data = model_df['units_sold']

    model = ARIMA(
        sales_data,
        order=(2, 1, 2)
    )

    fitted_model = model.fit()

    forecast = fitted_model.forecast(
        steps=12
    )

    future_df = pd.DataFrame({
        'month': range(
            len(sales_data) + 1,
            len(sales_data) + 13
        ),
        'forecast_sales': forecast
    })

    return future_df