
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pybit.unified_trading import HTTP

st.set_page_config(
    page_title="Market Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 MARKET INTELLIGENCE")
st.caption("Live public market data · Bybit")

@st.cache_resource
def get_client():
    return HTTP(testnet=False)

@st.cache_data(ttl=15)
def get_tickers():
    client = get_client()
    return client.get_tickers(category="linear")["result"]["list"]

@st.cache_data(ttl=30)
def get_candles(symbol, interval):
    client = get_client()
    result = client.get_kline(
        category="linear",
        symbol=symbol,
        interval=interval,
        limit=100
    )
    return result["result"]["list"]

try:
    tickers = get_tickers()
    symbols = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"]

    cols = st.columns(4)

    for col, symbol in zip(cols, symbols):
        item = next(
            (x for x in tickers if x["symbol"] == symbol),
            None
        )
        if item:
            col.metric(
                symbol,
                f'${float(item["lastPrice"]):,.2f}',
                f'{float(item["price24hPcnt"]) * 100:.2f}%'
            )

    st.divider()
    st.subheader("Market Chart")

    symbol = st.selectbox(
        "Velg instrument",
        ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"]
    )

    interval = st.selectbox(
        "Tidsintervall",
        ["1", "5", "15", "60", "240", "D"],
        index=2
    )

    candles = get_candles(symbol, interval)

    df = pd.DataFrame(
        candles,
        columns=[
            "time", "open", "high", "low",
            "close", "volume", "turnover"
        ]
    )

    for column in ["open", "high", "low", "close"]:
        df[column] = pd.to_numeric(df[column])

    df["time"] = pd.to_datetime(
        pd.to_numeric(df["time"]),
        unit="ms"
    )

    df = df.sort_values("time")

    fig = go.Figure(data=[
        go.Candlestick(
            x=df["time"],
            open=df["open"],
            high=df["high"],
            low=df["low"],
            close=df["close"],
            name=symbol
        )
    ])

    fig.update_layout(
        template="plotly_dark",
        height=600,
        xaxis_rangeslider_visible=False
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Data fra Bybit offentlig markeds-API. "
        "Dette er markedsdata, ikke ordreutførelse."
    )

except Exception as error:
    st.error("Kunne ikke hente markedsdata.")
    st.code(str(error))
    st.info("Kontroller internettforbindelsen og requirements.txt.")
