"""Secure market data collector using CCXT."""
import ccxt
import os
import logging
from security.key_manager import KeyManager

logger = logging.getLogger(__name__)

class MarketDataCollector:
    def __init__(self):
        self.key_mgr = KeyManager()
        self.exchange = None
        self._init_exchange()
    
    def _init_exchange(self):
        # Prefer public endpoints; keys optional for rate limits
        exchange_id = os.getenv("EXCHANGE", "binance")
        try:
            exchange_class = getattr(ccxt, exchange_id)
            config = {"enableRateLimit": True}
            api_key = self.key_mgr.get_api_key(exchange_id)
            if api_key:
                config["apiKey"] = api_key
                # Secret similarly from env
                secret = os.getenv(f"{exchange_id.upper()}_SECRET")
                if secret:
                    config["secret"] = secret
            self.exchange = exchange_class(config)
            logger.info(f"Initialized {exchange_id} data collector")
        except Exception as e:
            logger.error(f"Failed to init exchange: {e}")
            # Fallback to public
            self.exchange = getattr(ccxt, "binance")({"enableRateLimit": True})
    
    def fetch_ohlcv(self, symbol="BTC/USDT", timeframe="1h", limit=100):
        if not self.exchange:
            return None
        try:
            return self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        except Exception as e:
            logger.error(f"Data fetch error: {e}")
            return None
