
class ExecutionEngine:

    def __init__(self):
        self.real_trading_enabled = False
        self.pending_orders = []
        self.emergency_stop = False

    def request_order(
        self,
        platform,
        symbol,
        side,
        quantity,
        stop_loss,
        take_profit
    ):
        if self.emergency_stop:
            return {"status": "BLOCKED", "reason": "Emergency stop active"}

        if not self.real_trading_enabled:
            return {"status": "BLOCKED", "reason": "Trading not enabled"}

        if platform not in ["BYBIT", "MT5"]:
            return {"status": "ERROR", "reason": "Unsupported platform"}

        if side not in ["BUY", "SELL"]:
            return {"status": "ERROR", "reason": "Invalid side"}

        if quantity <= 0 or stop_loss <= 0 or take_profit <= 0:
            return {"status": "ERROR", "reason": "Invalid order values"}

        order = {
            "platform": platform,
            "symbol": symbol,
            "side": side,
            "quantity": quantity,
            "stop_loss": stop_loss,
            "take_profit": take_profit,
            "status": "AWAITING_USER_APPROVAL"
        }

        self.pending_orders.append(order)

        return order

    def emergency_stop_on(self):
        self.emergency_stop = True
        self.real_trading_enabled = False
        self.pending_orders.clear()
        return "EMERGENCY STOP ACTIVATED"

    def get_pending_orders(self):
        return self.pending_orders
