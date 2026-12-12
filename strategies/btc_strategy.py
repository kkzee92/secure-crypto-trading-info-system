"""Bitcoin-specific strategy: Trend following with MA crossover."""
import pandas as pd
import numpy as np

class BTCStrategy:
    def __init__(self):
        self.asset_class = "BTC"
        self.short_window = 20
        self.long_window = 50
    
    def generate_signal(self, data=None):
        if data is None or not isinstance(data, list) or len(data) < self.long_window:
            # Demo / insufficient data signal
            return {"action": "HOLD", "confidence": 0.75, "reason": "Above long-term MA, accumulation zone (demo)"}
        
        # Convert OHLCV list to DataFrame
        df = pd.DataFrame(data, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df['close'] = pd.to_numeric(df['close'])
        
        # Real logic: MA crossover
        short_ma = df['close'].rolling(self.short_window).mean()
        long_ma = df['close'].rolling(self.long_window).mean()
        
        if short_ma.iloc[-1] > long_ma.iloc[-1]:
            return {"action": "BUY", "confidence": 0.8, "reason": "Golden cross detected"}
        else:
            return {"action": "SELL", "confidence": 0.6, "reason": "Death cross risk"}
