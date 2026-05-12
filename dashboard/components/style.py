import streamlit as st


def apply_custom_style():

    st.markdown(
        """
        <style>

        .main {
            background-color: #0E1117;
        }

        h1, h2, h3 {
            color: white;
            font-weight: 700;
        }

        .stMetric {
            background-color: #1C1F26;
            padding: 20px;
            border-radius: 15px;
            border: 1px solid #2E3440;
        }

        .stPlotlyChart {
            background-color: #1C1F26;
            padding: 15px;
            border-radius: 15px;
        }

        section[data-testid="stSidebar"] {
            background-color: #161A22;
        }

        .css-1d391kg {
            background-color: #161A22;
        }

        .stDataFrame {
            border-radius: 12px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )