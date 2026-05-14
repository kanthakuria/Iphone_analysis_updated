import pandas as pd
import numpy as np


def detect_lifecycle_stage(model_df):

    df = model_df.copy()

    # ----------------------------------------
    # SALES GROWTH
    # ----------------------------------------

    df['growth_rate'] = (
        df['units_sold']
        .pct_change()
        .fillna(0)
    )

    # ----------------------------------------
    # ROLLING AVERAGE
    # ----------------------------------------

    df['rolling_sales'] = (
        df['units_sold']
        .rolling(window=3)
        .mean()
        .fillna(df['units_sold'])
    )

    # ----------------------------------------
    # SALES SLOPE
    # ----------------------------------------

    df['sales_slope'] = (
        df['rolling_sales']
        .diff()
        .fillna(0)
    )

    # ----------------------------------------
    # LIFECYCLE DETECTION
    # ----------------------------------------

    lifecycle_stage = []

    for _, row in df.iterrows():

        growth = row['growth_rate']

        slope = row['sales_slope']

        saturation = row[
            'market_saturation_percent'
        ]

        # ----------------------------------------
        # INTRODUCTION
        # ----------------------------------------

        if (
            saturation < 15
            and growth <= 0.15
        ):

            stage = "Introduction"

        # ----------------------------------------
        # GROWTH
        # ----------------------------------------

        elif (
            growth > 0.15
            and slope > 0
        ):

            stage = "Growth"

        # ----------------------------------------
        # MATURITY
        # ----------------------------------------

        elif (
            saturation >= 40
            and saturation <= 75
            and abs(slope) < 5
        ):

            stage = "Maturity"

        # ----------------------------------------
        # DECLINE
        # ----------------------------------------

        elif (
            slope < 0
            and saturation > 75
        ):

            stage = "Decline"

        else:

            stage = "Transition"

        lifecycle_stage.append(stage)

    df['detected_lifecycle_stage'] = (
        lifecycle_stage
    )

    return df