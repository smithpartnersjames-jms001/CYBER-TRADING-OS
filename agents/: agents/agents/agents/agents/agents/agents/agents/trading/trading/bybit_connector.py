from pybit.unified_trading import HTTP


class BybitConnector:
    def __init__(self, testnet=False):
        self.client = HTTP(testnet=testnet)

    def get_ticker(self, symbol="BTCUSDT"):
        try:
            response = self.client.get_tickers(
                category="linear",
                symbol=symbol
            )

            if response.get("retCode") != 0:
                return {"error": response.get("retMsg")}

            items = response["result"]["list"]

            if not items:
                return {"error": "Ingen markedsdata funnet"}

            ticker = items[0]

            return {
                "symbol": ticker.get("symbol"),
                "last_price": float(ticker.get("lastPrice", 0)),
                "bid": float(ticker.get("bid1Price", 0)),
                "ask": float(ticker.get("ask1Price", 0)),
                "volume_24h": float(ticker.get("volume24h", 0)),
                "price_change_24h": float(
                    ticker.get("price24hPcnt", 0)
                ) * 100
            }

        except Exception as error:
            return {"error": str(error)}

    def get_klines(self, symbol="BTCUSDT", interval="15", limit=100):
        try:
            response = self.client.get_kline(
                category="linear",
                symbol=symbol,
                interval=interval,
                limit=limit
            )

            if response.get("retCode") != 0:
                return {"error": response.get("retMsg")}

            return response["result"]["list"]

        except Exception as error:
            return {"error": str(error)}

    def get_orderbook(self, symbol="BTCUSDT"):
        try:
            response = self.client.get_orderbook(
                category="linear",
                symbol=symbol,
                limit=50
            )

            if response.get("retCode") != 0:
                return {"error": response.get("retMsg")}

            return response["result"]

        except Exception as error:
            return {"error": str(error)}
