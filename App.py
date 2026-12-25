import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pybit.unified_trading import HTTP
import os

st.set_page_config(
    page_title="CYBER TRADING OS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ CYBER TRADING OS")
st.caption("AI Trading & Cyber Intelligence Platform")

# Sidebar
st.sidebar.title("COMMAND CENTER")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Trading Terminal",
        "AI Agents",
        "Copy Trading",
        "Voice Center",
        "Risk Manager",
        "Cyber Intelligence"
    ]
)

# Dashboard
if page == "Dashboard":
    st.header("Trading Dashboard")

    c1, c2, c3 = st.columns(3)

    c1.metric("Account Balance", "$100,000", "Demo")
    c2.metric("Open Positions", "0")
    c3.metric("Daily P/L", "$0.00")

    st.info("Welcome to CYBER TRADING OS")

# Trading Terminal
elif page == "Trading Terminal":
    st.header("Trading Terminal")

    symbol = st.selectbox(
        "Market",
        ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"]
    )

    interval = st.selectbox(
        "Timeframe",
        ["1", "5", "15", "60", "240", "D"]
    )

    if st.button("Load Live Market Data"):
        try:
            client = HTTP(testnet=False)

            result = client.get_kline(
                category="linear",
                symbol=symbol,
                interval=interval,
                limit=100
            )

            data = result["result"]["list"]

            df = pd.DataFrame(
                data,
                columns=[
                    "time", "open", "high",
                    "low", "close", "volume", "turnover"
                ]
            )

            for col in ["open", "high", "low", "close"]:
                df[col] = pd.to_numeric(df[col])

            df = df.iloc[::-1]

            fig = go.Figure(
                data=[
                    go.Candlestick(
                        x=df["time"],
                        open=df["open"],
                        high=df["high"],
                        low=df["low"],
                        close=df["close"]
                    )
                ]
            )

            fig.update_layout(
                template="plotly_dark",
                height=600,
                xaxis_rangeslider_visible=False
            )

            st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(str(e))

# AI Agents
elif page == "AI Agents":
    st.header("AI Agent Command Center")

    agents = [
        "Master Trading Agent",
        "Bitcoin Agent",
        "Gold Agent",
        "Forex Agent",
        "Risk Manager",
        "News Intelligence",
        "Portfolio Agent",
        "Security Agent"
    ]

    agent = st.selectbox("Choose AI Agent", agents)

    question = st.text_area("Your instructions")

    if st.button("Send instruction"):
        st.info("Agent configuration ready. AI API integration required.")

# Copy Trading
elif page == "Copy Trading":
    st.header("Copy Trading")

    st.text_input("Master Bot Name")
    st.slider("Risk per follower (%)", 0.1, 5.0, 1.0)

    st.info("Copy trading engine requires account integration.")

# Voice Center
elif page == "Voice Center":
    st.header("Voice Command Center")

    st.selectbox(
        "Choose voice agent",
        ["Male Trading Agent", "Female Trading Agent"]
    )

    st.selectbox(
        "Language",
        ["Norwegian", "English", "Swedish", "German", "Arabic"]
    )

    st.info("Realtime voice API integration required.")

# Risk Manager
elif page == "Risk Manager":
    st.header("Risk Management")

    st.number_input("Maximum daily loss (%)", 0.1, 20.0, 2.0)
    st.number_input("Maximum risk per trade (%)", 0.1, 5.0, 1.0)

    st.warning("Risk limits must be enforced by the execution engine.")

# Cyber Intelligence
elif page == "Cyber Intelligence":
    st.header("Cyber Intelligence Center")

    st.write("Blockchain research and defensive security analysis.")

    st.info("Authorized security investigations only.")
