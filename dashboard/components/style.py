# import streamlit as st


# def apply_custom_style():

#     st.markdown(
#         """
#         <style>

#         .main {
#             background-color: #0E1117;
#         }

#         h1, h2, h3 {
#             color: white;
#             font-weight: 700;
#         }

#         .stMetric {
#             background-color: #1C1F26;
#             padding: 20px;
#             border-radius: 15px;
#             border: 1px solid #2E3440;
#         }

#         .stPlotlyChart {
#             background-color: #1C1F26;
#             padding: 15px;
#             border-radius: 15px;
#         }

#         section[data-testid="stSidebar"] {
#             background-color: #161A22;
#         }

#         .css-1d391kg {
#             background-color: #161A22;
#         }

#         .stDataFrame {
#             border-radius: 12px;
#         }

#         </style>
#         """,
#         unsafe_allow_html=True
#     )

import streamlit as st


def apply_custom_style():
    st.markdown(
        """
        <style>
        :root {
            --bg: #f6f9fc;
            --bg-2: #eef6ff;
            --panel: rgba(255, 255, 255, 0.78);
            --panel-strong: rgba(255, 255, 255, 0.94);
            --line: rgba(148, 163, 184, 0.22);
            --line-strong: rgba(59, 130, 246, 0.28);
            --text: #0f172a;
            --muted: #64748b;
            --soft: #94a3b8;
            --blue: #2563eb;
            --blue-2: #38bdf8;
            --cyan: #06b6d4;
            --green: #10b981;
            --amber: #f59e0b;
            --red: #ef4444;
            --shadow: 0 18px 45px rgba(15, 23, 42, 0.08);
            --shadow-soft: 0 10px 28px rgba(15, 23, 42, 0.06);
            --radius: 18px;
        }

        * {
            font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display",
                        "SF Pro Text", "Inter", "Segoe UI", sans-serif !important;
            letter-spacing: 0 !important;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            background: var(--bg) !important;
        }

        .stApp {
            color: var(--text);
            background:
                radial-gradient(circle at 8% 8%, rgba(56, 189, 248, 0.22), transparent 26%),
                radial-gradient(circle at 88% 12%, rgba(37, 99, 235, 0.15), transparent 24%),
                linear-gradient(135deg, #fbfdff 0%, #f4f9ff 44%, #eef6ff 100%) !important;
        }

        .stApp,
        .stApp div,
        .stApp span,
        .stApp label {
            color: var(--text);
        }

        .main .block-container {
            max-width: 1440px;
            padding-top: 2.1rem;
            padding-left: 2.6rem;
            padding-right: 2.6rem;
            padding-bottom: 3rem;
        }

        #MainMenu,
        footer {
            visibility: hidden;
        }

        header,
        [data-testid="stHeader"],
        .stAppHeader {
            background: transparent !important;
        }

        [data-testid="stToolbar"] {
            right: 1.5rem !important;
        }

        /* Typography */

        h1 {
            color: var(--text) !important;
            font-size: 30px !important;
            font-weight: 450 !important;
            line-height: 1.0 !important;
            margin: 0 0 0.35rem 0 !important;
        }

        h1::after {
            content: "";
            display: block;
            width: 92px;
            height: 5px;
            margin-top: 16px;
            border-radius: 999px;
            background: linear-gradient(90deg, var(--blue), var(--blue-2), var(--green));
            box-shadow: 0 10px 22px rgba(37, 99, 235, 0.24);
        }

        h2 {
            color: #111827 !important;
            font-size: clamp(1.45rem, 2vw, 2rem) !important;
            font-weight: 780 !important;
            line-height: 1.18 !important;
            margin-top: 1rem !important;
            margin-bottom: 1rem !important;
        }   

        h3 {
            color: #1e293b !important;
            font-size: 1.12rem !important;
            font-weight: 720 !important;
            margin-top: 1.4rem !important;
        }

        p,
        label,
        span,
        div {
            color: inherit;
        }

        .stMarkdown,
        .stText,
        p {
            color: #475569 !important;
            font-size: 0.98rem;
            line-height: 1.65;
        }

        hr {
            margin: 2rem 0 1.3rem 0 !important;
            border: 0 !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.35), transparent) !important;
        }

        /* Sidebar */

        section[data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.7) !important;
            border-right: 1px solid rgba(148, 163, 184, 0.22) !important;
            box-shadow: 18px 0 55px rgba(15, 23, 42, 0.07);
            backdrop-filter: blur(28px) saturate(160%);
            -webkit-backdrop-filter: blur(28px) saturate(160%);
        }

        section[data-testid="stSidebar"] > div {
            background:
                linear-gradient(180deg, rgba(255,255,255,0.92), rgba(241,248,255,0.78)) !important;
            padding-top: 1.25rem;
        }

        section[data-testid="stSidebar"] .block-container {
            padding: 1.35rem 1rem 1.5rem 1rem !important;
        }

        section[data-testid="stSidebar"] h1 {
            font-size: 1.45rem !important;
            color: #0f172a !important;
            margin-bottom: 0 !important;
        }

        section[data-testid="stSidebar"] h1::after {
            width: 58px;
            height: 4px;
            margin-top: 12px;
        }

        section[data-testid="stSidebar"] hr {
            margin: 1.15rem 0 1.25rem 0 !important;
            background: rgba(148, 163, 184, 0.24) !important;
        }

        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: #475569 !important;
            font-weight: 650 !important;
        }

        section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
            margin-bottom: 0.55rem;
        }

        section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
            color: #64748b !important;
            font-size: 0.82rem !important;
            font-weight: 800 !important;
            text-transform: uppercase;
        }

        div[role="radiogroup"] {
            display: flex;
            flex-direction: column;
            gap: 0.55rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label {
            position: relative;
            min-height: 48px;
            padding: 0.82rem 0.95rem 0.82rem 1rem !important;
            border-radius: 15px !important;
            border: 1px solid rgba(148, 163, 184, 0.18) !important;
            background: rgba(255, 255, 255, 0.56) !important;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.035);
            transition: transform 220ms ease, box-shadow 220ms ease,
                        border-color 220ms ease, background 220ms ease;
            cursor: pointer;
            overflow: hidden;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
            transform: translateX(5px);
            background: rgba(255, 255, 255, 0.92) !important;
            border-color: rgba(37, 99, 235, 0.32) !important;
            box-shadow: 0 12px 28px rgba(37, 99, 235, 0.12);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
            color: #ffffff !important;
            border-color: rgba(37, 99, 235, 0.34) !important;
            background:
                linear-gradient(135deg, #2563eb 0%, #1d4ed8 58%, #0891b2 100%) !important;
            box-shadow: 0 16px 34px rgba(37, 99, 235, 0.25);
            transform: translateX(5px);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked)::before {
            content: "";
            position: absolute;
            inset: 0;
            background: linear-gradient(120deg, transparent 0%, rgba(255,255,255,0.22) 45%, transparent 70%);
            transform: translateX(-120%);
            animation: nav-shine 3s ease-in-out infinite;
        }

        @keyframes nav-shine {
            0% { transform: translateX(-120%); }
            45%, 100% { transform: translateX(130%); }
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label p {
            color: #334155 !important;
            font-size: 0.94rem !important;
            font-weight: 720 !important;
            position: relative;
            z-index: 2;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
            color: #ffffff !important;
            font-weight: 800 !important;
        }

        section[data-testid="stSidebar"] input[type="radio"] {
            transform: scale(0.9);
            accent-color: #2563eb;
        }

        section[data-testid="stSidebar"] label:has(input:checked) input[type="radio"] {
            accent-color: #ffffff;
        }

        /* Main content cards */

        [data-testid="stVerticalBlock"] {
            gap: 1rem;
        }

        [data-testid="column"] {
            padding: 0 0.45rem !important;
        }

        div[data-testid="stMetric"],
        [data-testid="metric-container"] {
            position: relative;
            min-height: 132px;
            padding: 1.35rem 1.25rem !important;
            border-radius: var(--radius);
            border: 1px solid var(--line);
            background:
                linear-gradient(145deg, rgba(255,255,255,0.92), rgba(238,246,255,0.68));
            box-shadow: var(--shadow-soft);
            backdrop-filter: blur(22px) saturate(155%);
            -webkit-backdrop-filter: blur(22px) saturate(155%);
            overflow: hidden;
            transition: transform 240ms ease, box-shadow 240ms ease,
                        border-color 240ms ease, background 240ms ease;
        }

        div[data-testid="stMetric"]::before,
        [data-testid="metric-container"]::before {
            content: "";
            position: absolute;
            left: 0;
            top: 0;
            width: 100%;
            height: 4px;
            background: linear-gradient(90deg, var(--blue), var(--blue-2), var(--green));
            opacity: 0.78;
        }

        div[data-testid="stMetric"]::after,
        [data-testid="metric-container"]::after {
            content: "";
            position: absolute;
            right: -35px;
            bottom: -40px;
            width: 110px;
            height: 110px;
            border-radius: 50%;
            background: rgba(56, 189, 248, 0.13);
            pointer-events: none;
        }

        div[data-testid="stMetric"]:hover,
        [data-testid="metric-container"]:hover {
            transform: translateY(-6px);
            border-color: var(--line-strong);
            background:
                linear-gradient(145deg, rgba(255,255,255,0.98), rgba(231,244,255,0.78));
            box-shadow: 0 22px 46px rgba(37, 99, 235, 0.14);
        }

        [data-testid="stMetricLabel"] {
            color: #64748b !important;
            font-size: 0.78rem !important;
            font-weight: 800 !important;
            text-transform: uppercase;
        }

        [data-testid="stMetricValue"] {
            color: #0f172a !important;
            font-size: clamp(1.55rem, 2.4vw, 2.15rem) !important;
            font-weight: 850 !important;
            line-height: 1.12 !important;
            word-break: break-word;
        }

        [data-testid="stMetricDelta"] {
            color: #059669 !important;
            font-weight: 750 !important;
        }

        /* Charts */

        .stPlotlyChart {
            position: relative;
            padding: 1.15rem;
            margin: 0.45rem 0 1.25rem 0;
            border-radius: 22px;
            border: 1px solid rgba(148, 163, 184, 0.2);
            background:
                linear-gradient(145deg, rgba(255,255,255,0.94), rgba(241,248,255,0.76));
            box-shadow: var(--shadow-soft);
            backdrop-filter: blur(24px) saturate(160%);
            -webkit-backdrop-filter: blur(24px) saturate(160%);
            overflow: hidden;
            transition: transform 240ms ease, box-shadow 240ms ease, border-color 240ms ease;
        }

        .stPlotlyChart:hover {
            transform: translateY(-4px);
            border-color: rgba(37, 99, 235, 0.24);
            box-shadow: 0 24px 52px rgba(37, 99, 235, 0.12);
        }

        .stPlotlyChart .js-plotly-plot,
        .stPlotlyChart .plot-container {
            border-radius: 16px;
            overflow: hidden;
        }

        .stPlotlyChart svg {
            border-radius: 16px;
        }

        /* Controls */

        .stSelectbox,
        .stMultiSelect,
        .stTextInput,
        .stNumberInput {
            margin-bottom: 0.5rem;
        }

        [data-testid="stSelectbox"] label p,
        [data-testid="stMultiSelect"] label p,
        [data-testid="stTextInput"] label p,
        [data-testid="stNumberInput"] label p {
            color: #475569 !important;
            font-size: 0.86rem !important;
            font-weight: 750 !important;
        }

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] {
            min-height: 46px;
            border-radius: 14px !important;
            border: 1px solid rgba(148, 163, 184, 0.28) !important;
            background: rgba(255, 255, 255, 0.88) !important;
            color: #0f172a !important;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.04);
            transition: border-color 180ms ease, box-shadow 180ms ease;
        }

        div[data-baseweb="select"] div,
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] input,
        div[data-baseweb="popover"] div,
        div[data-baseweb="popover"] span,
        [role="listbox"] div,
        [role="option"] div,
        [role="option"] span {
            color: #0f172a !important;
        }

        div[data-baseweb="select"] input::placeholder,
        div[data-baseweb="input"] input::placeholder {
            color: #64748b !important;
            opacity: 1 !important;
        }

        div[data-baseweb="popover"],
        div[data-baseweb="popover"] > div,
        [role="listbox"] {
            background: #ffffff !important;
            border-color: rgba(148, 163, 184, 0.28) !important;
            box-shadow: 0 18px 42px rgba(15, 23, 42, 0.14) !important;
        }

        [role="option"] {
            background: #ffffff !important;
        }

        [role="option"]:hover,
        [role="option"][aria-selected="true"] {
            background: #eaf4ff !important;
        }

        div[data-baseweb="tag"] {
            background: #dbeafe !important;
            color: #1e3a8a !important;
            border: 1px solid rgba(37, 99, 235, 0.18) !important;
        }

        div[data-baseweb="tag"] span {
            color: #1e3a8a !important;
        }

        div[data-baseweb="select"] > div:hover,
        div[data-baseweb="input"]:hover {
            border-color: rgba(37, 99, 235, 0.42) !important;
            box-shadow: 0 9px 24px rgba(37, 99, 235, 0.1);
        }

        div[data-baseweb="select"] > div:focus-within,
        div[data-baseweb="input"]:focus-within {
            border-color: rgba(37, 99, 235, 0.72) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.12);
        }

        /* Buttons */

        .stButton button,
        .stDownloadButton button,
        button[kind="primary"] {
            border: 0 !important;
            border-radius: 14px !important;
            color: #ffffff !important;
            background: linear-gradient(135deg, #2563eb 0%, #0891b2 100%) !important;
            box-shadow: 0 14px 28px rgba(37, 99, 235, 0.2);
            font-weight: 800 !important;
            min-height: 46px;
            padding: 0.72rem 1.15rem !important;
            transition: transform 190ms ease, box-shadow 190ms ease, filter 190ms ease;
        }

        .stButton button:hover,
        .stDownloadButton button:hover,
        button[kind="primary"]:hover {
            transform: translateY(-3px);
            filter: brightness(1.03);
            box-shadow: 0 18px 36px rgba(37, 99, 235, 0.28);
        }

        .stButton button:active,
        .stDownloadButton button:active {
            transform: translateY(-1px);
        }

        /* Tables */

        .stDataFrame,
        [data-testid="stDataFrame"] {
            padding: 0.85rem;
            border-radius: 20px;
            border: 1px solid rgba(148, 163, 184, 0.2);
            background: rgba(255, 255, 255, 0.88);
            box-shadow: var(--shadow-soft);
            backdrop-filter: blur(22px);
            -webkit-backdrop-filter: blur(22px);
            overflow: hidden;
        }

        [data-testid="stTable"] {
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid rgba(148, 163, 184, 0.18);
            box-shadow: var(--shadow-soft);
        }

        /* Alerts */

        [data-testid="stAlert"] {
            border-radius: 16px !important;
            border: 1px solid rgba(148, 163, 184, 0.18) !important;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.055);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
        }

        [data-testid="stAlert"] div {
            font-weight: 650 !important;
        }

        .stSuccess [data-testid="stAlert"] {
            background: rgba(236, 253, 245, 0.9) !important;
        }

        .stInfo [data-testid="stAlert"] {
            background: rgba(239, 246, 255, 0.9) !important;
        }

        .stWarning [data-testid="stAlert"] {
            background: rgba(255, 251, 235, 0.92) !important;
        }

        .stError [data-testid="stAlert"] {
            background: rgba(254, 242, 242, 0.92) !important;
        }

        /* Tabs */

        [data-baseweb="tab-list"] {
            gap: 0.5rem;
            padding: 0.45rem;
            border-radius: 16px;
            border: 1px solid rgba(148, 163, 184, 0.18);
            background: rgba(255, 255, 255, 0.64);
            box-shadow: 0 8px 22px rgba(15, 23, 42, 0.045);
        }

        button[data-baseweb="tab"] {
            height: 42px;
            padding: 0 1.05rem !important;
            border-radius: 12px !important;
            color: #64748b !important;
            font-weight: 800 !important;
            background: transparent !important;
            transition: background 180ms ease, color 180ms ease, box-shadow 180ms ease;
        }

        button[data-baseweb="tab"]:hover {
            color: #2563eb !important;
            background: rgba(37, 99, 235, 0.08) !important;
        }

        button[data-baseweb="tab"][aria-selected="true"] {
            color: #ffffff !important;
            background: linear-gradient(135deg, #2563eb 0%, #0891b2 100%) !important;
            box-shadow: 0 10px 22px rgba(37, 99, 235, 0.22);
        }

        button[data-baseweb="tab"] p {
            color: inherit !important;
            font-weight: inherit !important;
        }

        /* Spinner */

        [data-testid="stSpinner"] {
            padding: 0.85rem 1rem;
            border-radius: 16px;
            background: rgba(255, 255, 255, 0.76);
            border: 1px solid rgba(148, 163, 184, 0.18);
            box-shadow: var(--shadow-soft);
        }

        [data-testid="stSpinner"] div {
            color: #2563eb !important;
            font-weight: 750 !important;
        }

        /* Footer markdown */

        center {
            display: block;
            margin-top: 0.75rem;
            padding: 1.1rem;
            border-radius: 18px;
            color: #64748b !important;
            background: rgba(255, 255, 255, 0.52);
            border: 1px solid rgba(148, 163, 184, 0.16);
            box-shadow: 0 8px 22px rgba(15, 23, 42, 0.045);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            font-weight: 650;
        }

        /* Scrollbar */

        ::-webkit-scrollbar {
            width: 10px;
            height: 10px;
        }

        ::-webkit-scrollbar-track {
            background: rgba(226, 232, 240, 0.55);
        }

        ::-webkit-scrollbar-thumb {
            background: linear-gradient(180deg, #93c5fd, #38bdf8);
            border-radius: 999px;
            border: 2px solid rgba(241, 245, 249, 0.9);
        }

        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(180deg, #60a5fa, #0891b2);
        }

        /* Smooth entrance animation */

        .main .block-container > div {
            animation: page-in 420ms ease both;
        }

        @keyframes page-in {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *,
            *::before,
            *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }
        }

        /* Responsive */

        @media (max-width: 992px) {
            .main .block-container {
                padding-left: 1.25rem;
                padding-right: 1.25rem;
            }

            div[data-testid="stMetric"],
            [data-testid="metric-container"] {
                min-height: 118px;
                padding: 1.05rem !important;
            }

            .stPlotlyChart {
                padding: 0.7rem;
                border-radius: 18px;
            }
        }

        @media (max-width: 768px) {
            h1 {
                font-size: 2rem !important;
            }

            h2 {
                font-size: 1.45rem !important;
            }

            .main .block-container {
                padding-top: 1rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }

            section[data-testid="stSidebar"] {
                border-right: 0 !important;
                box-shadow: none;
            }

            [data-testid="column"] {
                padding: 0.25rem 0 !important;
            }

            [data-baseweb="tab-list"] {
                overflow-x: auto;
                flex-wrap: nowrap;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
