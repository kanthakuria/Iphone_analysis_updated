import numpy as np
from scipy.optimize import curve_fit


# ----------------------------------------
# GOMPERTZ FUNCTION
# ----------------------------------------

def gompertz_function(
    t,
    a,
    b,
    c
):

    return (
        a
        *
        np.exp(
            -b * np.exp(-c * t)
        )
    )


# ----------------------------------------
# FIT GOMPERTZ MODEL
# ----------------------------------------

def fit_gompertz_model(model_df):

    t = model_df[
        'month_since_launch'
    ].values

    y = model_df[
        'cumulative_sales'
    ].values

    # ----------------------------------------
    # INITIAL PARAMETER GUESS
    # ----------------------------------------

    initial_guess = [
        max(y),
        5,
        0.1
    ]

    # ----------------------------------------
    # CURVE FITTING
    # ----------------------------------------

    params, _ = curve_fit(
        gompertz_function,
        t,
        y,
        p0=initial_guess,
        maxfev=10000
    )

    a, b, c = params

    predicted = gompertz_function(
        t,
        a,
        b,
        c
    )

    # ----------------------------------------
    # MODEL OUTPUT
    # ----------------------------------------

    return {
        'max_market_size': round(a, 2),
        'displacement_factor': round(b, 4),
        'growth_factor': round(c, 4),
        'predicted_sales': predicted
    }