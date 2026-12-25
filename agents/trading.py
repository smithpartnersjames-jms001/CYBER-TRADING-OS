
class TradingAgent:

    def __init__(self):
        self.name = "Trading Intelligence Agent"

    def analyze(self, symbol, timeframe, market_data):
        return {
            "agent": self.name,
            "symbol": symbol,
            "timeframe": timeframe,
            "market_data": market_data,
            "analysis": (
                "Market data received. "
                "Further technical analysis required."
            ),
            "status": "ANALYSIS_ONLY",
            "trade_executed": False
        }

    def instructions(self):
        return """
        You are a professional trading analyst.

        Analyze:
        - Market structure
        - Break of Structure (BOS)
        - Fair Value Gaps (FVG)
        - Liquidity sweeps
        - Support and resistance
        - EMA and RSI
        - Entry and exit scenarios
        - Risk/reward

        Never invent market prices.
        Never guarantee profits.
        Never execute trades without authorization.
        """
