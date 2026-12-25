
class ForexIntelligenceAgent:

    def __init__(self):
        self.name = "CYBER Forex & Gold Intelligence"

        self.markets = [
            "EURUSD",
            "GBPUSD",
            "USDJPY",
            "AUDUSD",
            "USDCAD",
            "USDCHF",
            "XAUUSD",
            "XAGUSD",
            "NAS100",
            "US30",
            "US500"
        ]

    def get_supported_markets(self):
        return self.markets

    def analyze_market(self, symbol, timeframe, market_data):

        if symbol not in self.markets:
            return {
                "status": "ERROR",
                "message": "Unsupported market"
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
                "Support and Resistance",
                "Session Analysis",
                "Volatility Analysis",
                "Dollar Strength"
            ],
            "status": "READY_FOR_ANALYSIS",
            "execution_enabled": False
        }

    def get_instructions(self):

        return """
        You are an advanced Forex and Gold analyst.

        Analyze:
        - EURUSD and GBPUSD
        - USD strength and DXY
        - Gold (XAUUSD)
        - Silver (XAGUSD)
        - NAS100, US30 and US500
        - London and New York sessions
        - Liquidity sweeps
        - BOS and FVG
        - EMA and RSI
        - Economic calendar
        - Volatility and risk/reward

        Identify potential LONG, SHORT or WAIT scenarios.

        Never invent market prices.
        Never guarantee profits.
        Never execute trades independently.
        """
