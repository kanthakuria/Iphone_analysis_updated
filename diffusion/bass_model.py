import numpy as np
from scipy.optimize import curve_fit


def bass_function(t, p, q, m):

    return m * (
        (1 - np.exp(-(p + q) * t))
        /
        (1 + (q / p) * np.exp(-(p + q) * t))
    )


def fit_bass_model(model_df):

    t = model_df[
        'month_since_launch'
    ].values

    y = model_df[
        'cumulative_sales'
    ].values

    params, _ = curve_fit(
        bass_function,
        t,
        y,
        bounds=(0, [1, 1, 100000])
    )

    p, q, m = params

    predicted = bass_function(
        t,
        p,
        q,
        m
    )

    return p, q, m, predicted