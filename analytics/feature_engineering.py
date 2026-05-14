import pandas as pd
import numpy as np


def create_features(df):

    engineered_df = df.copy()

    # ----------------------------------------
    # SALES GROWTH RATE
    # ----------------------------------------

    engineered_df['sales_growth_rate'] = (
        engineered_df
        .groupby('model')['units_sold']
        .pct_change()
        .fillna(0)
    )

    # ----------------------------------------
    # ROLLING SALES AVERAGE
    # ----------------------------------------

    engineered_df['rolling_avg_sales'] = (
        engineered_df
        .groupby('model')['units_sold']
        .rolling(window=3)
        .mean()
        .reset_index(level=0, drop=True)
    )

    engineered_df[
        'rolling_avg_sales'
    ] = engineered_df[
        'rolling_avg_sales'
    ].fillna(
        engineered_df['units_sold']
    )

    # ----------------------------------------
    # SALES MOMENTUM
    # ----------------------------------------

    engineered_df['sales_momentum'] = (
        engineered_df['units_sold']
        -
        engineered_df['rolling_avg_sales']
    )

    # ----------------------------------------
    # LAG FEATURES
    # ----------------------------------------

    engineered_df['previous_month_sales'] = (
        engineered_df
        .groupby('model')['units_sold']
        .shift(1)
        .fillna(0)
    )

    engineered_df['two_month_lag_sales'] = (
        engineered_df
        .groupby('model')['units_sold']
        .shift(2)
        .fillna(0)
    )

    # ----------------------------------------
    # SALES ACCELERATION
    # ----------------------------------------

    engineered_df['sales_acceleration'] = (
        engineered_df['sales_growth_rate']
        .diff()
        .fillna(0)
    )

    # ----------------------------------------
    # MARKET STRENGTH SCORE
    # ----------------------------------------

    engineered_df['market_strength_score'] = (
        (
            engineered_df['battery_score']
            +
            engineered_df['camera_score']
            +
            engineered_df['ai_demand_index']
        ) / 3
    )

    # ----------------------------------------
    # PRICE EFFICIENCY
    # ----------------------------------------

    engineered_df['price_efficiency'] = (
        engineered_df['units_sold']
        /
        engineered_df['price_usd']
    )

    # ----------------------------------------
    # COMPETITION IMPACT
    # ----------------------------------------

    engineered_df['competition_impact'] = (
        engineered_df['competitor_pressure']
        *
        engineered_df['promotion_score']
    )

    # ----------------------------------------
    # NORMALIZED SALES
    # ----------------------------------------

    engineered_df['normalized_sales'] = (
        (
            engineered_df['units_sold']
            -
            engineered_df['units_sold'].min()
        )
        /
        (
            engineered_df['units_sold'].max()
            -
            engineered_df['units_sold'].min()
        )
    )

    return engineered_df