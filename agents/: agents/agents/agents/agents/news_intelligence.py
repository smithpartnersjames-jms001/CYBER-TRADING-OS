
from datetime import datetime, timezone


class NewsIntelligenceAgent:

    def __init__(self):
        self.name = "CYBER News Intelligence"

        self.categories = [
            "Bitcoin",
            "Cryptocurrency",
            "Forex",
            "Gold",
            "Silver",
            "Oil",
            "Stock Indices",
            "Federal Reserve",
            "Interest Rates",
            "Geopolitics",
            "Economic Calendar"
        ]

    def get_categories(self):
        return self.categories

    def analyze_news(self, headline, source, published_at=None):

        if not headline or not headline.strip():
            return {
                "status": "ERROR",
                "message": "News headline is required"
            }

        return {
            "agent": self.name,
            "headline": headline,
            "source": source,
            "published_at": published_at,
            "analyzed_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "impact_categories": self.categories,
            "status": "PENDING_AI_ANALYSIS",
            "trade_executed": False
        }

    def get_instructions(self):

        return """
        You are CYBER News Intelligence.

        Analyze verified financial and geopolitical news.

        Focus on:
        - Bitcoin and cryptocurrency
        - Federal Reserve decisions
        - Inflation and interest rates
        - Employment reports
        - Gold and silver
        - Oil markets
        - Forex and USD strength
        - NAS100, US30 and US500

        For every news event:

        1. Identify the original source.
        2. Check publication date and time.
        3. Separate facts from speculation.
        4. Explain potential market impact.
        5. Identify affected instruments.
        6. Explain bullish and bearish scenarios.
        7. Identify uncertainty.

        Never invent breaking news.
        Never guarantee market direction.
        Never execute trades.
        """

    def status(self):
        return {
            "agent": self.name,
            "status": "READY",
            "live_news_connected": False
        }
