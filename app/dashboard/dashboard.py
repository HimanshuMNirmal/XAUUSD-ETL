import streamlit as st

from app.dashboard.load_data import (
    load_gold_metrics,
    load_gold_prices
)

from app.dashboard.charts import (
    create_price_chart,
    create_sma_chart,
    create_volatility_chart,
    create_direction_chart,
    create_wick_chart,
    create_body_range_chart,
    create_spread_histogram,
    create_moving_average_chart
)

from app.dashboard.indicators import add_sma

from app.alerts.volatility_alert import (
    check_volatility_alert
)

from app.export.export_metrics import (
    export_metrics
)

from streamlit_autorefresh import st_autorefresh


st.set_page_config(
    page_title="XAU/USD Pipeline Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        .stApp {
            background-color: #0f172a;
            color: white;
        }

        .main-title {
            font-size: 42px;
            font-weight: 700;
            color: #f8fafc;
            margin-bottom: 5px;
        }

        .sub-title {
            font-size: 16px;
            color: #94a3b8;
            margin-bottom: 25px;
        }

        .metric-card {
            background: linear-gradient(135deg, #1e293b, #0f172a);
            padding: 20px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0px 4px 20px rgba(0,0,0,0.25);
            text-align: center;
        }

        .metric-title {
            color: #cbd5e1;
            font-size: 14px;
            margin-bottom: 10px;
        }

        .metric-value {
            color: #facc15;
            font-size: 30px;
            font-weight: bold;
        }

        .chart-container {
            background: #111827;
            padding: 12px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.08);
            margin-bottom: 18px;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
        }

        div[data-testid="stDataFrame"] {
            border-radius: 15px;
            overflow: hidden;
            border: 1px solid rgba(255,255,255,0.08);
            background-color: #111827;
        }

        hr {
            border-color: rgba(255,255,255,0.08);
        }
    </style>
""", unsafe_allow_html=True)

st_autorefresh(
    interval=30000,
    key="gold_dashboard_refresh"
)

st.markdown(
    '<div class="main-title">XAU/USD Real-Time Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '''
    <div class="sub-title">
        Live gold market analytics, volatility tracking,
        candle behavior insights, SMA trend monitoring
    </div>
    ''',
    unsafe_allow_html=True
)

df = load_gold_metrics()

prices = load_gold_prices()

prices = add_sma(prices, period=10)

check_volatility_alert(df)

export_metrics(df)

latest = df.iloc[0]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Latest Price</div>
            <div class="metric-value">
                {round(latest['close_price'], 2)}
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Spread</div>
            <div class="metric-value">
                {round(latest['spread'], 2)}
            </div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Volatility %</div>
            <div class="metric-value">
                {round(latest['volatility_percent'], 4)}
            </div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Direction</div>
            <div class="metric-value">
                {latest['candle_direction']}
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

sma_chart = create_sma_chart(prices)

price_chart = create_price_chart(prices)

moving_average_chart = create_moving_average_chart(df)

volatility_chart = create_volatility_chart(df)

direction_chart = create_direction_chart(df)

wick_chart = create_wick_chart(df)

body_range_chart = create_body_range_chart(df)

spread_histogram = create_spread_histogram(df)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        price_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        moving_average_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        volatility_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        wick_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

with chart_col2:

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        sma_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        direction_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        body_range_chart,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="chart-container">',
        unsafe_allow_html=True
    )

    st.plotly_chart(
        spread_histogram,
        width='stretch'
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("Recent Gold Metrics")

st.dataframe(
    df,
    width='stretch',
    height=450
)