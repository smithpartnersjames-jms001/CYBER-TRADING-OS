
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Optional
import uuid


@dataclass
class TradingBot:
    bot_id: str
    name: str
    platform: str
    market: str
    risk_level: str
    daily_target: float
    risk_per_trade: float
    strategy: str
    mode: str = "LIVE"
    enabled: bool = False
    approved: bool = False


class LiveStrategyEngine:

    def __init__(self):
        self.bots = {}
        self.emergency_stop = False
        self.max_daily_loss = 2.0

    def create_bot(
        self,
        name,
        platform,
        market,
        risk_level="LOW",
        daily_target=2.0,
        risk_per_trade=0.5,
        strategy="SMART MONEY"
    ):
        if not name:
            raise ValueError("Bot name required")

        if platform not in ["BYBIT", "MT5"]:
            raise ValueError("Unsupported platform")

        if risk_level not in ["LOW", "MEDIUM", "HIGH"]:
            raise ValueError("Invalid risk level")

        if not 0 < risk_per_trade <= 1:
            raise ValueError("Risk per trade must be 0-1%")

        if not 0 < daily_target <= 100:
            raise ValueError("Invalid daily target")

        bot_id = str(uuid.uuid4())[:8]

        bot = TradingBot(
            bot_id=bot_id,
            name=name,
            platform=platform,
            market=market,
            risk_level=risk_level,
            daily_target=daily_target,
            risk_per_trade=risk_per_trade,
            strategy=strategy
        )

        self.bots[bot_id] = bot

        return asdict(bot)

    def approve_bot(self, bot_id):
        bot = self.bots[bot_id]
        bot.approved = True
        return {"status": "APPROVED", "bot": bot_id}

    def start_bot(self, bot_id):
        if self.emergency_stop:
            return {"status": "BLOCKED", "reason": "Emergency stop"}

        bot = self.bots[bot_id]

        if not bot.approved:
            return {
                "status": "BLOCKED",
                "reason": "Owner approval required"
            }

        bot.enabled = True

        return {
            "status": "READY",
            "mode": bot.mode,
            "bot": bot.name,
            "message": "Bot enabled. Execution connector must be verified."
        }

    def stop_bot(self, bot_id):
        self.bots[bot_id].enabled = False
        return {"status": "STOPPED"}

    def emergency_stop_all(self):
        self.emergency_stop = True

        for bot in self.bots.values():
            bot.enabled = False

        return {"status": "ALL BOTS STOPPED"}

    def get_bots(self):
        return [asdict(bot) for bot in self.bots.values()]

    def system_status(self):
        return {
            "system": "CYBER TRADING OS",
            "engine": "LIVE STRATEGY ENGINE",
            "execution_connected": False,
            "emergency_stop": self.emergency_stop,
            "bots": len(self.bots),
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }
