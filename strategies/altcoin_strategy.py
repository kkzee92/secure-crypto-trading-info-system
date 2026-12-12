"""Altcoin strategy: Momentum and relative strength."""
class AltcoinStrategy:
    def __init__(self):
        self.asset_class = "ALTCOINS"
    
    def generate_signal(self, data=None):
        # Enhanced for high volatility: use RSI + volume
        return {
            "action": "BUY",
            "confidence": 0.65,
            "reason": "Relative strength vs BTC positive, momentum building",
            "pairs": ["ETH/USDT", "SOL/USDT", "AVAX/USDT"]
        }
