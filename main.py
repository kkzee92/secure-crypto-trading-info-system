#!/usr/bin/env python3
"""
Main orchestrator for the Secure Crypto Trading Information System.
Collects data, applies asset-class strategies, generates signals with security logging.
"""
import os
import logging
from datetime import datetime
from strategies.btc_strategy import BTCStrategy
from strategies.altcoin_strategy import AltcoinStrategy
from strategies.stablecoin_strategy import StablecoinStrategy
from strategies.defi_strategy import DeFiStrategy
from security.audit_logger import AuditLogger
from security.key_manager import KeyManager
from data_collectors.market_data import MarketDataCollector

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    audit = AuditLogger()
    key_mgr = KeyManager()
    collector = MarketDataCollector()
    
    audit.log_event("system_start", {"timestamp": datetime.utcnow().isoformat()})
    
    # Initialize strategies
    btc = BTCStrategy()
    alts = AltcoinStrategy()
    stables = StablecoinStrategy()
    defi = DeFiStrategy()
    
    # Optional: fetch real data
    btc_data = collector.fetch_ohlcv("BTC/USDT")
    
    # Generate signals
    try:
        btc_signal = btc.generate_signal(btc_data)
        alt_signal = alts.generate_signal()
        stable_signal = stables.generate_signal()
        defi_signal = defi.generate_signal()
        
        logger.info(f"BTC Signal: {btc_signal}")
        logger.info(f"Altcoin Signal: {alt_signal}")
        logger.info(f"Stablecoin Signal: {stable_signal}")
        logger.info(f"DeFi Signal: {defi_signal}")
        
        audit.log_event("signals_generated", {
            "btc": btc_signal,
            "alts": alt_signal,
            "stables": stable_signal,
            "defi": defi_signal
        })
    except Exception as e:
        audit.log_event("error", {"message": str(e)})
        logger.error(f"Error generating signals: {e}")
    
    audit.log_event("system_shutdown", {})

if __name__ == "__main__":
    main()
