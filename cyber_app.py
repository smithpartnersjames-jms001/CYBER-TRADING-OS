
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pybit.unified_trading import HTTP

st.set_page_config(
    page_title="CYBER TRADING OS",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ CYBER TRADING OS")
st.caption("AI Trading • Multi-Agent Intelligence • Copy Trading")

# CONNECTION
@st.cache_resource
def bybit():
    return HTTP(testnet=False)

# NAVIGATION
pages = [
    "Command Dashboard",
    "Live Markets",
    "AI Agents",
    "Trading Strategies",
    "Copy Trading",
    "Portfolio",
    "Risk Management",
    "Voice Center",
    "Security Center"
]

page = st.sidebar.radio("MAIN NAVIGATION", pages)

st.sidebar.divider()
st.sidebar.write("SYSTEM STATUS")
st.sidebar.success("APPLICATION ONLINE")
st.sidebar.info("Public market data enabled")
st.sidebar.warning("Live order execution not connected")

# COMMAND DASHBOARD
if page == "Command Dashboard":

    st.header("Master Command Dashboard")

    c1, c2, c3 = st.columns(3)
    c1.metric("AI Agents", "8")
    c2.metric("Market Data", "Bybit LIVE")
    c3.metric("Execution", "Not connected")

    st.subheader("Trading Command Center")

    instruction = st.text_area(
        "Give your trading system instructions",
        placeholder="Analyze BTCUSDT using BOS, FVG and liquidity sweeps..."
    )

    if st.button("SUBMIT INSTRUCTION"):
        if instruction.strip():
            st.session_state["last_instruction"] = instruction
            st.success("Instruction received by interface.")

    st.write("Latest instruction:")
    st.write(st.session_state.get("last_instruction", "No instructions yet."))

# LIVE MARKETS
elif page == "Live Markets":

    st.header("Live Market Intelligence")

    symbol = st.selectbox(
        "Select market",
        ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"]
    )

    interval = st.selectbox(
        "Timeframe",
        ["1", "5", "15", "60", "240", "D"]
    )

    if st.button("REFRESH MARKET DATA"):
        try:
            client = bybit()

            ticker = client.get_tickers(
                category="linear",
                symbol=symbol
            )["result"]["list"][0]

            st.metric(
                symbol,
                f'${float(ticker["lastPrice"]):,.4f}',
                f'{float(ticker["price24hPcnt"]) * 100:.2f}%'
            )

            candles = client.get_kline(
                category="linear",
                symbol=symbol,
                interval=interval,
                limit=100
            )["result"]["list"]

            df = pd.DataFrame(
                candles,
                columns=[
                    "time", "open", "high", "low",
                    "close", "volume", "turnover"
                ]
            )

            df["time"] = pd.to_datetime(
                pd.to_numeric(df["time"]),
                unit="ms"
            )

            for col in ["open", "high", "low", "close"]:
                df[col] = pd.to_numeric(df[col])

            df = df.sort_values("time")

            fig = go.Figure(data=[
                go.Candlestick(
                    x=df["time"],
                    open=df["open"],
                    high=df["high"],
                    low=df["low"],
                    close=df["close"]
                )
            ])

            fig.update_layout(
                template="plotly_dark",
                height=550
            )

            st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Market connection error: {e}")

# AI AGENTS
elif page == "AI Agents":

    st.header("AI Agent Control Center")

    agents = [
        "Master Commander",
        "Crypto Intelligence",
        "Forex Intelligence",
        "Market Intelligence",
        "News Intelligence",
        "Portfolio Intelligence",
        "Risk Intelligence",
        "Security Intelligence"
    ]

    for agent in agents:
        st.write("🧠", agent)

# TRADING STRATEGIES
elif page == "Trading Strategies":

    st.header("AI Strategy Management")

    name = st.text_input("Bot name")
    market = st.selectbox(
        "Market",
        ["BTCUSDT", "ETHUSDT", "XAUUSD", "EURUSD", "NAS100"]
    )

    risk = st.selectbox(
        "Risk level",
        ["LOW", "MEDIUM", "HIGH"]
    )

    target = st.number_input(
        "Daily target (%)",
        min_value=0.1,
        max_value=100.0,
        value=2.0
    )

    if st.button("CREATE BOT"):
        if name.strip():
            if "bots" not in st.session_state:
                st.session_state.bots = []

            st.session_state.bots.append({
                "name": name,
                "market": market,
                "risk": risk,
                "target": target
            })

            st.success("Bot profile created.")

    for bot in st.session_state.get("bots", []):
        st.write(bot)

# COPY TRADING
elif page == "Copy Trading":

    st.header("Copy Trading Center")

    st.subheader("Master Bots")

    st.info(
        "Create your own strategies and prepare "
        "them for follower accounts."
    )

    st.write("Copy execution connector: Not connected")

# PORTFOLIO
elif page == "Portfolio":

    st.header("Portfolio Intelligence")

    st.info(
        "Connect Bybit or MT5 account to retrieve "
        "private account balances and positions."
    )

# RISK MANAGEMENT
elif page == "Risk Management":

    st.header("Risk Control Center")

    daily_loss = st.number_input(
        "Maximum daily loss (%)",
        min_value=0.1,
        max_value=100.0,
        value=2.0
    )

    trade_risk = st.number_input(
        "Risk per trade (%)",
        min_value=0.1,
        max_value=2.0,
        value=0.5
    )

    st.write("Daily loss limit:", daily_loss, "%")
    st.write("Risk per trade:", trade_risk, "%")

    if st.button("EMERGENCY STOP", type="primary"):
        st.session_state["emergency_stop"] = True

    if st.session_state.get("emergency_stop", False):
        st.error("EMERGENCY STOP REQUESTED")

# VOICE CENTER
elif page == "Voice Center":

    st.header("Voice Command Center")

    st.info("Realtime voice backend is not connected yet.")

    st.write("Select your AI agent:")

    st.selectbox(
        "Agent",
        ["Master Commander", "Trading Agent",
         "Crypto Agent", "Forex Agent"]
    )

    st.write("Voice languages:")
    st.write("Norwegian • English • German • Swedish • Spanish")

# SECURITY
elif page == "Security Center":

    st.header("Security Intelligence")

    st.success("Public market data requires no API credentials.")

    st.warning(
        "Never expose API keys in public GitHub files. "
        "Use deployment secrets and disable withdrawal permissions."
    )

    st.write("Private API connection: Not configured")

st.divider()

st.caption(
    "CYBER TRADING OS | Master Control Interface | "
    "Live public market data"
)
