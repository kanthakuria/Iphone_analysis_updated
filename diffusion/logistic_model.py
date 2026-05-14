import numpy as np
from scipy.optimize import curve_fit


# ----------------------------------------
# LOGISTIC GROWTH FUNCTION
# ----------------------------------------

def logistic_function(
    t,
    L,
    k,
    x0
):

    return (
        L
        /
        (
            1
            +
            np.exp(
                -k * (t - x0)
            )
        )
    )


# ----------------------------------------
# FIT LOGISTIC MODEL
# ----------------------------------------

def fit_logistic_model(model_df):

    t = model_df[
        'month_since_launch'
    ].values

    y = model_df[
        'cumulative_sales'
    ].values

    # ----------------------------------------
    # INITIAL PARAMETERS
    # ----------------------------------------

    initial_guess = [
        max(y),
        0.3,
        np.median(t)
    ]

    # ----------------------------------------
    # CURVE FITTING
    # ----------------------------------------

    params, _ = curve_fit(
        logistic_function,
        t,
        y,
        p0=initial_guess,
        maxfev=10000
    )

    L, k, x0 = params

    predicted = logistic_function(
        t,
        L,
        k,
        x0
    )

    # ----------------------------------------
    # RETURN RESULTS
    # ----------------------------------------

    return {
        'market_capacity': round(L, 2),
        'growth_rate': round(k, 4),
        'midpoint': round(x0, 2),
        'predicted_sales': predicted
    }