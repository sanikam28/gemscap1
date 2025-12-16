# ingest.py
import time
import random

def stream_tick(symbol: str) -> dict:
    """
    Returns a single tick.
    Streamlit will call this repeatedly via reruns.
    """
    return {
        "ts": time.time(),          # epoch seconds
        "symbol": symbol,
        "price": 50000 + random.uniform(-50, 50),
        "qty": random.uniform(0.1, 5)
    }
