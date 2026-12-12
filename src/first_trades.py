import pandas as pd

trades = pd.DataFrame({
    "trade_id": ["T001", "T002", "T003"],
    "security": ["INFY", "TCS", "RELIANCE"],
    "side": ["BUY", "SELL", "BUY"],
    "quantity": [100, 50, 200],
    "price": [1500.0, 3900.0, 2800.0],
    "counterparty": ["BROKER_A", "BROKER_B", "BROKER_A"],
    "trade_date": ["2026-12-10", "2026-12-10", "2026-12-11"],
})
trades["amount"] = trades["quantity"] * trades["price"]
print(trades)