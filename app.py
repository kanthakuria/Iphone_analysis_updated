import streamlit as st
import plotly.express as px
import pandas as pd
import plotly.io as pio

from analytics.preprocessing import load_data
from diffusion.bass_model import fit_bass_model
from analytics.correlation_analysis import (
    get_correlation_matrix
)
from survival.kaplan_meier import (
    run_survival_analysis
)
from recommendation.recommendation_engine import (
    generate_recommendation
)
from dashboard.components.style import (
    apply_custom_style
)


#---------------
from analytics.lifecycle_detection import (
    detect_lifecycle_stage
)

from diffusion.logistic_model import (
    fit_logistic_model
)

from diffusion.gompertz_model import (
    fit_gompertz_model
)

from analytics.market_analysis import (
    analyze_region_sales,
    analyze_category_performance,
    get_top_models,
    analyze_market_saturation,
    analyze_price_segments,
    generate_market_insights
)

pio.templates["iphone_light"] = pio.templates["plotly_white"]
pio.templates["iphone_light"].layout.update(
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#0f172a"),
    title=dict(font=dict(color="#0f172a")),
    xaxis=dict(
        color="#334155",
        gridcolor="rgba(148, 163, 184, 0.25)",
        zerolinecolor="rgba(100, 116, 139, 0.35)",
    ),
    yaxis=dict(
        color="#334155",
        gridcolor="rgba(148, 163, 184, 0.25)",
        zerolinecolor="rgba(100, 116, 139, 0.35)",
    ),
    legend=dict(font=dict(color="#334155")),
)
px.defaults.template = "iphone_light"
px.defaults.color_discrete_sequence = [
    "#2563eb",
    "#0891b2",
    "#10b981",
    "#f59e0b",
    "#ef4444",
    "#7c3aed",
]


st.set_page_config(
    page_title="iPhone Models Lifecycle analytics System",
    layout="wide"
)
apply_custom_style() #add newly
df = load_data()

st.title("📱 iPhone Model Lifecycle Analysis")

st.sidebar.title("Navigation")
st.sidebar.markdown(
    """
    ## 📱 Lifecycle System
    Advanced Product Analytics
    """
)

page = st.sidebar.radio(
    "Select Module",
    [
        "Executive Overview",
        "Lifecycle Analytics",
        "Diffusion Modeling",
        "Correlation Intelligence",
        "Survival Analysis",
        "Recommendation Engine",
        "Dataset Explorer",
        "Market Intelligence"
    ]
)

# ----------------------------------------
# EXECUTIVE OVERVIEW
# ----------------------------------------

if page == "Executive Overview":

    st.header("📊 Executive Overview")

    total_models = df['model'].nunique()

    total_sales = int(df['units_sold'].sum())

    avg_lifecycle = round(
        df.groupby('model')['month_since_launch'].max().mean(),
        1
    )

    top_model = (
        df.groupby('model')['units_sold']
        .sum()
        .idxmax()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Models",
        total_models
    )

    col2.metric(
        "Total Sales",
        total_sales
    )

    col3.metric(
        "Average Lifecycle",
        f"{avg_lifecycle} Months"
    )

    col4.metric(
        "Top Selling Model",
        top_model
    )

    # ----------------------------------------
    # GLOBAL SALES TREND
    # ----------------------------------------

    monthly_sales = (
        df.groupby('month_since_launch')['units_sold']
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly_sales,
        x='month_since_launch',
        y='units_sold',
        title='Global Sales Trend',
        markers=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        key="exec_global_trend"  # ADD THIS LINE
    )

    # ----------------------------------------
    # CATEGORY SALES
    # ----------------------------------------

    category_sales = (
        df.groupby('category')['units_sold']
        .sum()
        .reset_index()
    )

    bar_fig = px.bar(
        category_sales,
        x='category',
        y='units_sold',
        title='Category-wise Sales'
    )

    st.plotly_chart(
        bar_fig,
        use_container_width=True,
        key="exec_category_bar"  # ADD THIS LINE
    )


# ----------------------------------------
# LIFECYCLE ANALYTICS
# ----------------------------------------

if page == "Lifecycle Analytics":

    st.header("📈 Lifecycle Analytics")

    model_list = df['model'].unique()

    selected_model = st.selectbox(
        "Select iPhone Model",
        model_list
    )

    model_df = df[
    df['model'] == selected_model
    ]

    model_df = detect_lifecycle_stage(
        model_df
    )

    # ----------------------------------------
    # KPI METRICS
    # ----------------------------------------

    peak_sales = model_df['units_sold'].max()

    total_model_sales = model_df['units_sold'].sum()

    saturation = round(
        model_df['market_saturation_percent'].max(),
        2
    )

    lifecycle_stage = (
    model_df.iloc[-1][
        'detected_lifecycle_stage'
    ]
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Peak Sales",
        peak_sales
    )

    col2.metric(
        "Total Sales",
        total_model_sales
    )

    col3.metric(
        "Market Saturation",
        f"{saturation}%"
    )

    col4.metric(
        "Current Lifecycle Stage",
        lifecycle_stage
    )

    # ----------------------------------------
    # MONTHLY SALES TREND
    # ----------------------------------------

    sales_fig = px.line(
        model_df,
        x='month_since_launch',
        y='units_sold',
        title='Monthly Sales Trend',
        markers=True
    )

    st.plotly_chart(
        sales_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # ADOPTION CURVE
    # ----------------------------------------

    adoption_fig = px.line(
        model_df,
        x='month_since_launch',
        y='cumulative_sales',
        title='Cumulative Adoption Curve',
        markers=True
    )

    st.plotly_chart(
        adoption_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # LIFECYCLE STAGE DISTRIBUTION
    # ----------------------------------------

    lifecycle_count = (
        model_df['lifecycle_stage']
        .value_counts()
        .reset_index()
    )

    lifecycle_count.columns = [
        'stage',
        'count'
    ]

    pie_fig = px.pie(
        lifecycle_count,
        names='stage',
        values='count',
        title='Lifecycle Stage Distribution'
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # REGION-WISE SALES
    # ----------------------------------------

    region_sales = (
        model_df.groupby('region')['units_sold']
        .sum()
        .reset_index()
    )

    region_fig = px.bar(
        region_sales,
        x='region',
        y='units_sold',
        title='Region-wise Sales'
    )

    st.plotly_chart(
        region_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # SATURATION PROGRESSION
    # ----------------------------------------

    saturation_fig = px.area(
        model_df,
        x='month_since_launch',
        y='market_saturation_percent',
        title='Market Saturation Progress'
    )

    st.plotly_chart(
        saturation_fig,
        use_container_width=True
    )

# ----------------------------------------
# DIFFUSION MODELING
# ----------------------------------------

elif page == "Diffusion Modeling":

    st.header("🧠 Diffusion Modeling")

    model_list = df['model'].unique()

    selected_model = st.selectbox(
        "Select Model",
        model_list,
        key="diffusion_model"
    )

    model_df = df[
        df['model'] == selected_model
    ]

    # ----------------------------------------
    # FIT BASS MODEL
    # ----------------------------------------

    p, q, m, predicted = fit_bass_model(
        model_df
    )
    # ----------------------------------------
    # LOGISTIC MODEL
    # ----------------------------------------

    logistic_result = fit_logistic_model(
        model_df
    )

    # ----------------------------------------
    # GOMPERTZ MODEL
    # ----------------------------------------

    gompertz_result = fit_gompertz_model(
        model_df
    )
    # ----------------------------------------
    # DISPLAY METRICS
    # ----------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Innovation Coefficient (p)",
        round(p, 4)
    )

    col2.metric(
        "Imitation Coefficient (q)",
        round(q, 4)
    )

    col3.metric(
        "Market Potential (m)",
        int(m)
    )

    # ----------------------------------------
    # ACTUAL VS PREDICTED
    # ----------------------------------------

    # diffusion_df = model_df.copy()
    # diffusion_df['predicted_sales'] = predicted
    diffusion_df = model_df.copy()

    # ----------------------------------------
    # BASS PREDICTION
    # ----------------------------------------

    diffusion_df[
        'bass_prediction'
    ] = predicted

    # ----------------------------------------
    # LOGISTIC PREDICTION
    # ----------------------------------------

    diffusion_df[
        'logistic_prediction'
    ] = logistic_result[
        'predicted_sales'
    ]

    # ----------------------------------------
    # GOMPERTZ PREDICTION
    # ----------------------------------------

    diffusion_df[
        'gompertz_prediction'
    ] = gompertz_result[
        'predicted_sales'
    ]

    diffusion_fig = px.line(
        diffusion_df,
        x='month_since_launch',
        y=[
        'cumulative_sales',
        'bass_prediction',
        'logistic_prediction',
        'gompertz_prediction'
    ],
        title='Bass Diffusion Model Fit'
    )

    st.plotly_chart(
        diffusion_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # INTERPRETATION
    # ----------------------------------------

    st.subheader("Model Interpretation")

    if q > p:

        st.success(
            "Strong imitation effect detected. "
            "Word-of-mouth adoption dominates."
        )

    else:

        st.warning(
            "Innovation-driven adoption dominates."
        )

    if m > 5000:

        st.info(
            "Large remaining market potential detected."
        )

    else:

        st.info(
            "Market approaching saturation."
        )

# ----------------------------------------
# CORRELATION INTELLIGENCE
# ----------------------------------------

elif page == "Correlation Intelligence":

    st.header("📊 Correlation Intelligence")

    # ----------------------------------------
    # CORRELATION MATRIX
    # ----------------------------------------

    correlation_matrix = get_correlation_matrix(df)

    heatmap_fig = px.imshow(
        correlation_matrix,
        text_auto=True,
        aspect='auto',
        title='Feature Correlation Heatmap'
    )

    st.plotly_chart(
        heatmap_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # PRICE VS SALES
    # ----------------------------------------

    price_sales_fig = px.scatter(
        df,
        x='price_usd',
        y='units_sold',
        color='category',
        size='battery_score',
        hover_data=['model'],
        title='Price vs Sales'
    )

    st.plotly_chart(
        price_sales_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # PROMOTION VS SALES
    # ----------------------------------------

    promotion_fig = px.scatter(
        df,
        x='promotion_score',
        y='units_sold',
        color='category',
        hover_data=['model'],
        title='Promotion Impact on Sales'
    )

    st.plotly_chart(
        promotion_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # COMPETITOR PRESSURE
    # ----------------------------------------

    competitor_fig = px.scatter(
        df,
        x='competitor_pressure',
        y='units_sold',
        color='category',
        hover_data=['model'],
        title='Competitor Pressure vs Sales'
    )

    st.plotly_chart(
        competitor_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # BATTERY VS SURVIVAL
    # ----------------------------------------

    battery_fig = px.scatter(
        df,
        x='battery_score',
        y='market_saturation_percent',
        color='category',
        hover_data=['model'],
        title='Battery Score vs Market Saturation'
    )

    st.plotly_chart(
        battery_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # CAMERA VS SALES
    # ----------------------------------------

    camera_fig = px.scatter(
        df,
        x='camera_score',
        y='units_sold',
        color='category',
        hover_data=['model'],
        title='Camera Score vs Sales'
    )

    st.plotly_chart(
        camera_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # INSIGHTS
    # ----------------------------------------

    st.subheader("Analytical Insights")

    strongest_corr = (
        correlation_matrix['units_sold']
        .drop('units_sold')
        .abs()
        .idxmax()
    )

    corr_value = round(
        correlation_matrix[
            'units_sold'
        ][strongest_corr],
        2
    )

    st.success(
        f"Strongest relationship with sales: "
        f"{strongest_corr} ({corr_value})"
    )

# ----------------------------------------
# SURVIVAL ANALYSIS
# ----------------------------------------

elif page == "Survival Analysis":

    st.header("⏳ Survival Analysis")

    # ----------------------------------------
    # RUN SURVIVAL MODEL
    # ----------------------------------------

    survival_df = run_survival_analysis(
        df
    )

    # ----------------------------------------
    # SURVIVAL CURVE
    # ----------------------------------------

    survival_fig = px.line(
        survival_df,
        x='timeline',
        y='survival_probability',
        title='Kaplan-Meier Survival Curve',
        markers=True
    )

    st.plotly_chart(
        survival_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # CATEGORY SURVIVAL
    # ----------------------------------------

    category_survival = (
        df.groupby('category')
        ['month_since_launch']
        .max()
        .reset_index()
    )

    category_fig = px.bar(
        category_survival,
        x='category',
        y='month_since_launch',
        title='Average Lifecycle by Category'
    )

    st.plotly_chart(
        category_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # SURVIVAL RISK TABLE
    # ----------------------------------------

    risk_df = (
        df.groupby('model')
        ['month_since_launch']
        .max()
        .reset_index()
    )

    risk_df.columns = [
        'model',
        'lifecycle_duration'
    ]

    risk_df['risk_level'] = risk_df[
        'lifecycle_duration'
    ].apply(
        lambda x:
        "High Risk"
        if x < 18
        else (
            "Medium Risk"
            if x < 30
            else "Low Risk"
        )
    )

    st.subheader("Lifecycle Risk Analysis")

    st.dataframe(risk_df)

    # ----------------------------------------
    # KPI METRICS
    # ----------------------------------------

    avg_survival = round(
        risk_df['lifecycle_duration']
        .mean(),
        1
    )

    max_survival_model = (
        risk_df.loc[
            risk_df[
                'lifecycle_duration'
            ].idxmax()
        ]['model']
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Lifecycle",
        f"{avg_survival} Months"
    )

    col2.metric(
        "Longest Surviving Model",
        max_survival_model
    )

    # ----------------------------------------
    # SURVIVAL INSIGHTS
    # ----------------------------------------

    st.subheader("Survival Insights")

    st.info(
        "Higher survival probability indicates "
        "longer market sustainability."
    )

    st.success(
        "Premium models generally exhibit "
        "longer lifecycle duration."
    )

# ----------------------------------------
# RECOMMENDATION ENGINE
# ----------------------------------------

elif page == "Recommendation Engine":

    st.header("🤖 AI Recommendation Engine")

    model_list = df['model'].unique()

    selected_model = st.selectbox(
        "Select Model",
        model_list,
        key="recommendation_model"
    )

    model_df = df[
        df['model'] == selected_model
    ]

    # ----------------------------------------
    # GENERATE RECOMMENDATION
    # ----------------------------------------

    result = generate_recommendation(
        model_df
    )

    # ----------------------------------------
    # KPI METRICS
    # ----------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Market Saturation",
        f"{result['saturation']}%"
    )

    col2.metric(
        "Competitor Pressure",
        result['competitor_pressure']
    )

    col3.metric(
        "Forecast Sales",
        result['predicted_sales']
    )
#Animated KPI modified 
    st.metric(
    "Forecast Sales",
    result['predicted_sales'],
    "+12%"
    )
    # ----------------------------------------
    # RISK LEVEL
    # ----------------------------------------

    st.subheader("Risk Assessment")

    if result['risk'] == "High":

        st.error(
            f"Risk Level: {result['risk']}"
        )

    elif result['risk'] == "Medium":

        st.warning(
            f"Risk Level: {result['risk']}"
        )

    else:

        st.success(
            f"Risk Level: {result['risk']}"
        )

    # ----------------------------------------
    # RECOMMENDATION
    # ----------------------------------------

    st.subheader("AI Recommendation")

    st.info(
        result['recommendation']
    )

    # ----------------------------------------
    # DECLINE RATE
    # ----------------------------------------

    st.subheader("Lifecycle Analytics")

    st.write(
        f"Average Decline Rate: "
        f"{result['decline_rate']}%"
    )

    # ----------------------------------------
    # SALES TREND
    # ----------------------------------------
    # Define sales_fig BEFORE the tabs
    sales_fig = px.line(
        model_df,
        x='month_since_launch',
        y='units_sold',
        title='Lifecycle Sales Trend',
        markers=True
    )

    #Add tabs example
    tab1, tab2, tab3 = st.tabs([
    "Charts",
    "Insights",
    "Raw Data"
    ])

    with tab1:
        st.plotly_chart(sales_fig,use_container_width=True, key="lifecycle_sales")

    with tab2:
        st.write("Sales trend is declining after maturity stage.")

    with tab3:
        st.dataframe(model_df)
#end add tab

    trend_fig = px.line(
        model_df,
        x='month_since_launch',
        y='units_sold',
        title='Lifecycle Sales Trend',
        markers=True
    )

    st.plotly_chart(
        trend_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # FINAL DECISION
    # ----------------------------------------

    st.subheader("Strategic Decision")

    if result['risk'] == "High":

        st.error(
            "Recommended Action: "
            "Replace model within next launch cycle."
        )

    elif result['risk'] == "Medium":

        st.warning(
            "Recommended Action: "
            "Apply market optimization strategies."
        )

    else:

        st.success(
            "Recommended Action: "
            "Continue lifecycle expansion."
        )
# ----------------------------------------
# MARKET INTELLIGENCE
# ----------------------------------------

elif page == "Market Intelligence":

    st.header("🌍 Market Intelligence")

    # ----------------------------------------
    # REGION ANALYSIS
    # ----------------------------------------

    region_df = analyze_region_sales(
        df
    )

    region_fig = px.bar(
        region_df,
        x='region',
        y='units_sold',
        title='Region-wise Sales'
    )

    st.plotly_chart(
        region_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # CATEGORY ANALYSIS
    # ----------------------------------------

    category_df = (
        analyze_category_performance(df)
    )

    category_fig = px.bar(
        category_df,
        x='category',
        y='units_sold',
        title='Category Performance'
    )

    st.plotly_chart(
        category_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # TOP MODELS
    # ----------------------------------------

    top_models_df = get_top_models(df)

    top_fig = px.bar(
        top_models_df,
        x='model',
        y='units_sold',
        title='Top Selling Models'
    )

    st.plotly_chart(
        top_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # MARKET SATURATION
    # ----------------------------------------

    saturation_df = (
        analyze_market_saturation(df)
    )

    saturation_fig = px.bar(
        saturation_df,
        x='model',
        y='market_saturation_percent',
        title='Market Saturation'
    )

    st.plotly_chart(
        saturation_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # PRICE SEGMENT ANALYSIS
    # ----------------------------------------

    segment_df = analyze_price_segments(
        df
    )

    segment_fig = px.pie(
        segment_df,
        names='price_segment',
        values='units_sold',
        title='Price Segment Analysis'
    )

    st.plotly_chart(
        segment_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # MARKET INSIGHTS
    # ----------------------------------------

    insights = generate_market_insights(
        df
    )

    st.subheader("📌 Global Insights")

    st.success(
        f"Top Selling Model: "
        f"{insights['top_model']}"
    )

    st.info(
        f"Strongest Region: "
        f"{insights['strongest_region']}"
    )

    st.warning(
        f"Average Market Saturation: "
        f"{insights['average_market_saturation']}%"
    )

# ----------------------------------------
# DATASET EXPLORER
# ----------------------------------------

elif page == "Dataset Explorer":

    st.header("🗂 Dataset Explorer")

    # ----------------------------------------
    # FILTERS
    # ----------------------------------------

    st.sidebar.subheader("Dataset Filters")

    selected_category = st.sidebar.multiselect(
        "Select Category",
        options=df['category'].unique(),
        default=df['category'].unique()
    )

    selected_region = st.sidebar.multiselect(
        "Select Region",
        options=df['region'].unique(),
        default=df['region'].unique()
    )

    selected_models = st.sidebar.multiselect(
        "Select Models",
        options=df['model'].unique(),
        default=df['model'].unique()
    )

    # ----------------------------------------
    # FILTERED DATA
    # ----------------------------------------

    filtered_df = df[
        (df['category'].isin(selected_category))
        &
        (df['region'].isin(selected_region))
        &
        (df['model'].isin(selected_models))
    ]

    # ----------------------------------------
    # DATASET KPIs
    # ----------------------------------------

    total_rows = filtered_df.shape[0]

    total_models = filtered_df[
        'model'
    ].nunique()

    total_sales = int(
        filtered_df['units_sold'].sum()
    )

    avg_price = round(
        filtered_df['price_usd'].mean(),
        2
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Rows",
        total_rows
    )

    col2.metric(
        "Models",
        total_models
    )

    col3.metric(
        "Total Sales",
        total_sales
    )

    col4.metric(
        "Average Price",
        f"${avg_price}"
    )

    # ----------------------------------------
    # DATAFRAME VIEW
    # ----------------------------------------

    st.subheader("Filtered Dataset")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    # ----------------------------------------
    # SALES DISTRIBUTION
    # ----------------------------------------

    sales_dist_fig = px.histogram(
        filtered_df,
        x='units_sold',
        nbins=30,
        title='Sales Distribution'
    )

    st.plotly_chart(
        sales_dist_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # REGION SALES
    # ----------------------------------------

    region_sales = (
        filtered_df.groupby('region')
        ['units_sold']
        .sum()
        .reset_index()
    )
    region_fig = px.bar(
        region_sales,
        x='region',
        y='units_sold',
        title='Region-wise Total Sales'
    )

    st.plotly_chart(
        region_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # CATEGORY DISTRIBUTION
    # ----------------------------------------

    category_fig = px.pie(
        filtered_df,
        names='category',
        title='Category Distribution'
    )

    st.plotly_chart(
        category_fig,
        use_container_width=True
    )

    # ----------------------------------------
    # DOWNLOAD OPTION
    # ----------------------------------------

    csv = filtered_df.to_csv(
        index=False
    ).encode('utf-8')

    st.download_button(
        label="⬇ Download Filtered Dataset",
        data=csv,
        file_name='filtered_dataset.csv',
        mime='text/csv'
    )

st.markdown("---")

st.markdown(
    """
    <center>
    Developed by Kan & Palash<br>
    iPhone Model Life Cycle Analysis
    </center>
    """,
    unsafe_allow_html=True
)
