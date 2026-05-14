import pandas as pd
import numpy as np


# ----------------------------------------
# REGION SALES ANALYSIS
# ----------------------------------------

def analyze_region_sales(df):

    region_sales = (
        df.groupby('region')
        ['units_sold']
        .sum()
        .reset_index()
        .sort_values(
            by='units_sold',
            ascending=False
        )
    )

    return region_sales


# ----------------------------------------
# CATEGORY PERFORMANCE
# ----------------------------------------

def analyze_category_performance(df):

    category_analysis = (
        df.groupby('category')
        .agg({
            'units_sold': 'sum',
            'price_usd': 'mean',
            'market_saturation_percent': 'mean'
        })
        .reset_index()
    )

    return category_analysis


# ----------------------------------------
# TOP SELLING MODELS
# ----------------------------------------

def get_top_models(df, top_n=5):

    top_models = (
        df.groupby('model')
        ['units_sold']
        .sum()
        .reset_index()
        .sort_values(
            by='units_sold',
            ascending=False
        )
        .head(top_n)
    )

    return top_models


# ----------------------------------------
# MARKET SATURATION ANALYSIS
# ----------------------------------------

def analyze_market_saturation(df):

    saturation_df = (
        df.groupby('model')
        ['market_saturation_percent']
        .max()
        .reset_index()
        .sort_values(
            by='market_saturation_percent',
            ascending=False
        )
    )

    return saturation_df


# ----------------------------------------
# COMPETITOR PRESSURE ANALYSIS
# ----------------------------------------

def analyze_competitor_pressure(df):

    pressure_df = (
        df.groupby('model')
        ['competitor_pressure']
        .mean()
        .reset_index()
        .sort_values(
            by='competitor_pressure',
            ascending=False
        )
    )

    return pressure_df


# ----------------------------------------
# PRICE SEGMENT ANALYSIS
# ----------------------------------------

def analyze_price_segments(df):

    df = df.copy()

    conditions = [
        df['price_usd'] < 600,

        (
            (df['price_usd'] >= 600)
            &
            (df['price_usd'] < 1000)
        ),

        df['price_usd'] >= 1000
    ]

    labels = [
        'Budget',
        'Mid Range',
        'Premium'
    ]

    df['price_segment'] = np.select(
        conditions,
        labels,
        default='Other'
    )

    segment_analysis = (
        df.groupby('price_segment')
        ['units_sold']
        .sum()
        .reset_index()
    )

    return segment_analysis


# ----------------------------------------
# GLOBAL MARKET INSIGHTS
# ----------------------------------------

def generate_market_insights(df):

    top_model = (
        df.groupby('model')
        ['units_sold']
        .sum()
        .idxmax()
    )

    strongest_region = (
        df.groupby('region')
        ['units_sold']
        .sum()
        .idxmax()
    )

    avg_saturation = round(
        df['market_saturation_percent']
        .mean(),
        2
    )

    insights = {

        "top_model": top_model,

        "strongest_region":
        strongest_region,

        "average_market_saturation":
        avg_saturation
    }

    return insights