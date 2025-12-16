# storage.py
import pandas as pd

class TickStore:
    def __init__(self):
        self.df = pd.DataFrame(columns=["ts", "symbol", "price", "qty"])

    def add_tick(self, tick):
        self.df = pd.concat([self.df, pd.DataFrame([tick])], ignore_index=True)

    def resample(self, symbol, timeframe):
        d = self.df[self.df.symbol == symbol].copy()

        d["ts"] = pd.to_datetime(d["ts"], unit="s")
        d = d.set_index("ts")

        return (
            d.resample(timeframe)
             .agg({"price": "last", "qty": "sum"})
             .dropna()
        )
