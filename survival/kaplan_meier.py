from lifelines import KaplanMeierFitter
import pandas as pd


def run_survival_analysis(df):

    kmf = KaplanMeierFitter()

    durations = (
        df.groupby('model')
        ['month_since_launch']
        .max()
    )

    event_observed = [1] * len(durations)

    kmf.fit(
        durations,
        event_observed=event_observed,
        label='Product Survival'
    )

    survival_df = pd.DataFrame({
        'timeline': kmf.survival_function_.index,
        'survival_probability':
        kmf.survival_function_[
            'Product Survival'
        ].values
    })

    return survival_df