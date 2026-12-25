
class RiskEngine:

    def __init__(self):
        self.max_daily_loss_percent = 2.0
        self.max_risk_per_trade_percent = 1.0
        self.max_open_positions = 3
        self.emergency_stop = False

    def configure(self, daily_loss=2.0, risk_per_trade=1.0,
                  max_positions=3):

        if not 0 < daily_loss <= 100:
            raise ValueError("Invalid daily loss limit")

        if not 0 < risk_per_trade <= 5:
            raise ValueError("Invalid trade risk")

        if not 1 <= max_positions <= 20:
            raise ValueError("Invalid position limit")

        self.max_daily_loss_percent = daily_loss
        self.max_risk_per_trade_percent = risk_per_trade
        self.max_open_positions = max_positions

    def emergency_stop_on(self):
        self.emergency_stop = True
        return "EMERGENCY STOP ACTIVATED"

    def emergency_stop_off(self):
        self.emergency_stop = False
        return "Emergency stop deactivated"

    def check_trade(self, balance, daily_loss,
                    open_positions, risk_percent):

        if self.emergency_stop:
            return False, "EMERGENCY STOP ACTIVE"

        if balance <= 0:
            return False, "Invalid account balance"

        if daily_loss >= self.max_daily_loss_percent:
            return False, "Daily loss limit reached"

        if open_positions >= self.max_open_positions:
            return False, "Maximum positions reached"

        if risk_percent > self.max_risk_per_trade_percent:
            return False, "Trade risk exceeds limit"

        return True, "Trade passed risk checks"

    def position_size(self, balance, entry, stop_loss,
                      risk_percent=None):

        risk = risk_percent or self.max_risk_per_trade_percent

        if balance <= 0 or entry <= 0 or stop_loss <= 0:
            raise ValueError("Invalid input")

        if entry == stop_loss:
            raise ValueError("Entry and stop loss cannot match")

        if risk <= 0 or risk > self.max_risk_per_trade_percent:
            raise ValueError("Risk exceeds configured limit")

        risk_amount = balance * risk / 100
        quantity = risk_amount / abs(entry - stop_loss)

        return {
            "risk_amount": round(risk_amount, 2),
            "position_size": round(quantity, 8)
        }
