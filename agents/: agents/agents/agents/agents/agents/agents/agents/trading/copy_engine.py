
from datetime import datetime, timezone


class CopyTradingEngine:

    def __init__(self):
        self.master_bots = {}
        self.followers = {}
        self.enabled = False

    def create_master_bot(self, name, strategy, risk_percent):
        if not name or not strategy:
            raise ValueError("Name and strategy required")

        if not 0 < risk_percent <= 5:
            raise ValueError("Risk must be between 0 and 5%")

        bot_id = f"BOT-{len(self.master_bots) + 1}"

        self.master_bots[bot_id] = {
            "name": name,
            "strategy": strategy,
            "risk_percent": risk_percent,
            "status": "PAPER_ONLY",
            "created_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        return {
            "bot_id": bot_id,
            **self.master_bots[bot_id]
        }

    def add_follower(self, bot_id, follower_id, risk_percent):
        if bot_id not in self.master_bots:
            raise ValueError("Master bot not found")

        if not 0 < risk_percent <= 5:
            raise ValueError("Invalid follower risk")

        self.followers[follower_id] = {
            "bot_id": bot_id,
            "risk_percent": risk_percent,
            "status": "PAPER_ONLY"
        }

        return self.followers[follower_id]

    def stop_copying(self, follower_id):
        if follower_id not in self.followers:
            return False

        self.followers[follower_id]["status"] = "STOPPED"
        return True

    def get_overview(self):
        return {
            "master_bots": self.master_bots,
            "followers": self.followers,
            "enabled": self.enabled,
            "real_trading": False
        }
