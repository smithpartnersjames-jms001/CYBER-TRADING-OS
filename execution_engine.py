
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

"""
CYBER TRADING OS
ICT / SMART MONEY CONCEPTS ENGINE

Features:
- Fair Value Gap (FVG)
- Break of Structure (BOS)
- Change of Character (CHoCH)
- Liquidity Sweeps
- Order Blocks (basic heuristic)
- Premium / Discount
- Multi-timeframe compatible OHLC analysis

Input: pandas DataFrame with open, high, low, close.
All detections are analytical signals, not trade instructions.
"""

import pandas as pd


class ICTEngine:

    def __init__(self, swing_length=5, lookback=50):
        self.swing_length = swing_length
        self.lookback = lookback

    def validate(self, df):
        required = ["open", "high", "low", "close"]

        if not isinstance(df, pd.DataFrame):
            raise TypeError("Input must be a pandas DataFrame")

        missing = [c for c in required if c not in df.columns]

        if missing:
            raise ValueError(f"Missing OHLC columns: {missing}")

        data = df.copy()

        for col in required:
            data[col] = pd.to_numeric(data[col], errors="coerce")

        data = data.dropna(subset=required).reset_index(drop=True)

        if len(data) < self.swing_length * 2 + 5:
            raise ValueError("Not enough candles for analysis")

        if (
            (data["high"] < data["low"]).any()
            or (data["close"] > data["high"]).any()
            or (data["close"] < data["low"]).any()
        ):
            raise ValueError("Invalid OHLC candle data")

        return data

    def detect_fvg(self, df):
        gaps = []

        for i in range(2, len(df)):
            first = df.iloc[i - 2]
            third = df.iloc[i]

            # Bullish FVG
            if third["low"] > first["high"]:
                gaps.append({
                    "index": i,
                    "type": "BULLISH",
                    "top": float(third["low"]),
                    "bottom": float(first["high"]),
                    "mid": float(
                        (third["low"] + first["high"]) / 2
                    )
                })

            # Bearish FVG
            elif third["high"] < first["low"]:
                gaps.append({
                    "index": i,
                    "type": "BEARISH",
                    "top": float(first["low"]),
                    "bottom": float(third["high"]),
                    "mid": float(
                        (first["low"] + third["high"]) / 2
                    )
                })

        return gaps

    def detect_structure(self, df):
        events = []
        length = self.swing_length

        last_high = None
        last_low = None
        trend = None

        for i in range(length * 2, len(df)):

            window = df.iloc[i - length * 2:i + 1]
            current = df.iloc[i]

            pivot_high = df["high"].iloc[i - length]
            pivot_low = df["low"].iloc[i - length]

            left = df.iloc[i - length * 2:i - length]
            right = df.iloc[i - length + 1:i + 1]

            if (
                pivot_high >= left["high"].max()
                and pivot_high > right["high"].max()
            ):
                last_high = float(pivot_high)

            if (
                pivot_low <= left["low"].min()
                and pivot_low < right["low"].min()
            ):
                last_low = float(pivot_low)

            event = None

            if last_high is not None and current["close"] > last_high:
                event = "BULLISH"
                event_type = "BOS" if trend != "BEARISH" else "CHoCH"
                trend = "BULLISH"
                last_high = None

            elif last_low is not None and current["close"] < last_low:
                event = "BEARISH"
                event_type = "BOS" if trend != "BULLISH" else "CHoCH"
                trend = "BEARISH"
                last_low = None

            if event:
                events.append({
                    "index": i,
                    "type": event_type,
                    "direction": event,
                    "close": float(current["close"])
                })

        return events

    def detect_liquidity_sweeps(self, df):
        sweeps = []
        length = self.swing_length

        for i in range(length, len(df)):

            previous = df.iloc[i - length:i]
            candle = df.iloc[i]

            previous_high = previous["high"].max()
            previous_low = previous["low"].min()

            if (
                candle["high"] > previous_high
                and candle["close"] < previous_high
            ):
                sweeps.append({
                    "index": i,
                    "type": "BUY_SIDE_SWEEP",
                    "level": float(previous_high)
                })

            if (
                candle["low"] < previous_low
                and candle["close"] > previous_low
            ):
                sweeps.append({
                    "index": i,
                    "type": "SELL_SIDE_SWEEP",
                    "level": float(previous_low)
                })

        return sweeps

    def detect_order_blocks(self, df, structure):
        blocks = []

        for event in structure:
            i = event["index"]
            direction = event["direction"]

            start = max(0, i - 10)

            for j in range(i - 1, start - 1, -1):
                candle = df.iloc[j]

                if direction == "BULLISH" and candle["close"] < candle["open"]:
                    blocks.append({
                        "index": j,
                        "type": "BULLISH",
                        "top": float(candle["high"]),
                        "bottom": float(candle["low"]),
                        "confirmed_at": i
                    })
                    break

                if direction == "BEARISH" and candle["close"] > candle["open"]:
                    blocks.append({
                        "index": j,
                        "type": "BEARISH",
                        "top": float(candle["high"]),
                        "bottom": float(candle["low"]),
                        "confirmed_at": i
                    })
                    break

        return blocks

    def premium_discount(self, df):
        recent = df.tail(self.lookback)

        high = float(recent["high"].max())
        low = float(recent["low"].min())
        equilibrium = (high + low) / 2

        current = float(df["close"].iloc[-1])

        if current > equilibrium:
            zone = "PREMIUM"
        elif current < equilibrium:
            zone = "DISCOUNT"
        else:
            zone = "EQUILIBRIUM"

        return {
            "range_high": high,
            "range_low": low,
            "equilibrium": equilibrium,
            "current_price": current,
            "zone": zone
        }

    def analyze(self, df):
        data = self.validate(df)

        fvg = self.detect_fvg(data)
        structure = self.detect_structure(data)
        sweeps = self.detect_liquidity_sweeps(data)
        blocks = self.detect_order_blocks(data, structure)
        zones = self.premium_discount(data)

        return {
            "engine": "CYBER ICT ENGINE",
            "candles_analyzed": len(data),
            "current_price": float(data["close"].iloc[-1]),
            "fvg": fvg,
            "structure": structure,
            "liquidity_sweeps": sweeps,
            "order_blocks": blocks,
            "premium_discount": zones,
            "execution_enabled": False
        }


def analyze_market(df, timeframe="15m"):
    engine = ICTEngine()

    result = engine.analyze(df)
    result["timeframe"] = timeframe

    return result
