import pandas as pd


def generate_recommendation(model_df):

    latest = model_df.iloc[-1]

    saturation = latest[
        'market_saturation_percent'
    ]

    competitor_pressure = latest[
        'competitor_pressure'
    ]

    predicted_sales = latest[
        'predicted_next_month_sales'
    ]

    lifecycle_stage = latest[
        'lifecycle_stage'
    ]

    current_sales = latest[
        'units_sold'
    ]

    decline_rate = round(
        (
            model_df['units_sold']
            .pct_change()
            .mean()
        ) * 100,
        2
    )

    # ----------------------------------------
    # RECOMMENDATION LOGIC
    # ----------------------------------------

    if (
        saturation > 80
        and lifecycle_stage == "Decline"
    ):

        recommendation = (
            "Launch successor model immediately."
        )

        risk = "High"

    elif competitor_pressure > 6:

        recommendation = (
            "Increase promotion and pricing strategy."
        )

        risk = "Medium"

    elif predicted_sales > current_sales:

        recommendation = (
            "Product still has growth potential."
        )

        risk = "Low"

    else:

        recommendation = (
            "Monitor lifecycle trend carefully."
        )

        risk = "Medium"

    return {
        "recommendation": recommendation,
        "risk": risk,
        "saturation": saturation,
        "competitor_pressure":
        competitor_pressure,
        "decline_rate": decline_rate,
        "predicted_sales":
        predicted_sales
    }