import pandas as pd
import os
from datetime import datetime

def log_trade(entry_price, sl, tp, poi, direction, filename="trade_log.csv"):
    """
    Logs confirmed trades to CSV file.
    """
    log_entry = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "direction": direction,
        "entry_price": round(entry_price, 2),
        "stop_loss": round(sl, 2),
        "take_profit": round(tp, 2),
        "poi_price": round(poi['origin_price'], 2),
        "poi_type": poi['zone_type'],
        "bos_type": poi['bos_type'],
        "rr_ratio": round(abs((tp - entry_price) / (entry_price - sl)), 2)
    }

    os.makedirs("logs", exist_ok=True)
    filepath = os.path.join("logs", filename)

    df = pd.DataFrame([log_entry])
    if os.path.exists(filepath):
        df.to_csv(filepath, mode='a', header=False, index=False)
    else:
        df.to_csv(filepath, index=False)

    print(f"[LOG] Trade recorded in {filepath}")