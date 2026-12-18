"""
Synthetic trade data generator.
Creates two files: internal (UBS side) and counterparty side,
with a known set of planted breaks, plus an answer key.
"""
import random
from datetime import date, timedelta
import pandas as pd

random.seed(42)  # same data every run, so results are repeatable

# ---------- settings ----------
NUM_TRADES = 1000
BREAK_RATE = 0.08          # 8% of trades will have a break
SECURITIES = ["INFY", "TCS", "RELIANCE", "HDFCBANK", "ICICIBANK",
              "WIPRO", "SBIN", "ITC", "LT", "AXISBANK"]
COUNTERPARTIES = ["BROKER_A", "BROKER_B", "BROKER_C", "BROKER_D", "BROKER_E"]
PRICES = {"INFY": 1500, "TCS": 3900, "RELIANCE": 2800, "HDFCBANK": 1650,
          "ICICIBANK": 1100, "WIPRO": 450, "SBIN": 780, "ITC": 440,
          "LT": 3500, "AXISBANK": 1150}
START_DATE = date(2026, 12, 1)


# ---------- step 1: clean trades ----------
def make_clean_trades(n):
    rows = []
    for i in range(1, n + 1):
        sec = random.choice(SECURITIES)
        qty = random.choice([50, 100, 200, 500, 1000, 2000, 5000])
        price = round(PRICES[sec] * random.uniform(0.98, 1.02), 2)
        trade_date = START_DATE + timedelta(days=random.randint(0, 9))
        rows.append({
            "trade_id": f"T{i:06d}",
            "security": sec,
            "side": random.choice(["BUY", "SELL"]),
            "quantity": qty,
            "price": price,
            "amount": round(qty * price, 2),
            "currency": "INR",
            "counterparty": random.choice(COUNTERPARTIES),
            "trade_date": trade_date,
            "settlement_date": trade_date + timedelta(days=2),
        })
    return pd.DataFrame(rows)


# ---------- step 2: plant breaks ----------
def plant_breaks(internal, break_rate):
    counterparty = internal.copy()
    answer_key = []

    num_breaks = int(len(internal) * break_rate)
    break_ids = random.sample(list(internal["trade_id"]), num_breaks)
    break_types = ["quantity", "price", "date", "missing_internal",
                   "missing_counterparty", "duplicate"]

    for tid in break_ids:
        btype = random.choice(break_types)
        idx = counterparty.index[counterparty["trade_id"] == tid][0]

        if btype == "quantity":
            counterparty.at[idx, "quantity"] = int(counterparty.at[idx, "quantity"] * random.choice([0.1, 0.5, 2, 10]))
            counterparty.at[idx, "amount"] = round(counterparty.at[idx, "quantity"] * counterparty.at[idx, "price"], 2)

        elif btype == "price":
            counterparty.at[idx, "price"] = round(counterparty.at[idx, "price"] * random.choice([0.9, 0.99, 1.01, 1.1]), 2)
            counterparty.at[idx, "amount"] = round(counterparty.at[idx, "quantity"] * counterparty.at[idx, "price"], 2)

        elif btype == "date":
            shift = random.choice([-1, 1, 2])
            counterparty.at[idx, "trade_date"] = counterparty.at[idx, "trade_date"] + timedelta(days=shift)
            counterparty.at[idx, "settlement_date"] = counterparty.at[idx, "settlement_date"] + timedelta(days=shift)

        elif btype == "missing_counterparty":
            # UBS has it, counterparty does not
            counterparty = counterparty.drop(idx)

        elif btype == "missing_internal":
            # counterparty has it, UBS does not
            internal = internal[internal["trade_id"] != tid]

        elif btype == "duplicate":
            counterparty = pd.concat([counterparty, counterparty.loc[[idx]]], ignore_index=True)

        answer_key.append({"trade_id": tid, "break_type": btype})

    return internal.reset_index(drop=True), counterparty.reset_index(drop=True), pd.DataFrame(answer_key)


# ---------- step 3: run and save ----------
if __name__ == "__main__":
    clean = make_clean_trades(NUM_TRADES)
    internal, counterparty, answer_key = plant_breaks(clean, BREAK_RATE)

    internal.to_csv("data/internal_trades.csv", index=False)
    counterparty.to_csv("data/counterparty_trades.csv", index=False)
    answer_key.to_csv("data/answer_key.csv", index=False)

    print(f"Internal trades:      {len(internal)}")
    print(f"Counterparty trades:  {len(counterparty)}")
    print(f"Planted breaks:       {len(answer_key)}")
    print("\nBreaks by type:")
    print(answer_key["break_type"].value_counts())