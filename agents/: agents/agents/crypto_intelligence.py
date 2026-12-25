
class CryptoIntelligenceAgent:

    def __init__(self):
        self.name = "CYBER Crypto Intelligence"
        self.markets = [
            "BTCUSDT",
            "ETHUSDT",
            "SOLUSDT",
            "BNBUSDT",
            "XRPUSDT",
            "DOGEUSDT",
            "ADAUSDT",
            "AVAXUSDT"
        ]

    def get_supported_markets(self):
        return self.markets

    def analyze_market(self, symbol, timeframe, market_data):

        if symbol not in self.markets:
            return {
                "status": "ERROR",
                "message": "Unsupported crypto market"
            }

        if not market_data:
            return {
                "status": "NO_DATA",
                "message": "Live market data required"
            }

        return {
            "agent": self.name,
            "symbol": symbol,
            "timeframe": timeframe,
            "market_data": market_data,
            "analysis_modules": [
                "Market Structure",
                "BOS",
                "FVG",
                "Liquidity Sweeps",
                "EMA",
                "RSI",
                "Volume Analysis",
                "Support and Resistance"
            ],
            "status": "READY_FOR_ANALYSIS",
            "execution_enabled": False
        }

    def get_instructions(self):

        return """
        You are an advanced cryptocurrency analyst.

        Analyze:
        - Bitcoin market structure
        - Ethereum and altcoin correlations
        - Liquidity zones
        - Break of Structure
        - Fair Value Gaps
        - Volume and momentum
        - EMA trends
        - RSI divergence
        - Volatility
        - Market sentiment

        Identify potential LONG, SHORT or WAIT scenarios.

        Never invent prices or market data.
        Never promise profits.
        Never execute trades independently.
        """
