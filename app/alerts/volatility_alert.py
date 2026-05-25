import streamlit as st
from app.logging.logging import log_info

def check_volatility_alert(df):

    latest = df.iloc[0]

    if latest["volatility_percent"] > 0.05:

        message = (
            f"HIGH VOLATILITY ALERT: "
            f"{round(latest['volatility_percent'], 4)}%"
        )

        st.warning(message)

        log_info(message)

        return message

    return None