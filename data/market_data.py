import MetaTrader5 as mt5
import pandas as pd


def fetch_data(symbol, timeframe, n=500):
    """
    Fetch the latest n candles from MT5.
    Returns a formatted DataFrame.
    """

    tf_map = {
        "M15": mt5.TIMEFRAME_M15,
        "H4": mt5.TIMEFRAME_H4,
        "H1":mt5.TIMEFRAME_H1
    }

    tf_mt5 = tf_map.get(timeframe)

    if tf_mt5 is None:
        raise ValueError(f"Unsupported timeframe: {timeframe}")

    rates = mt5.copy_rates_from_pos(
        symbol,
        tf_mt5,
        0,
        n
    )

    if rates is None or len(rates) == 0:
        raise RuntimeError("No data received from MT5")

    df = pd.DataFrame(rates)

    df["time"] = pd.to_datetime(df["time"], unit="s")

    df.set_index("time", inplace=True)

    return df[
        [
            "open",
            "high",
            "low",
            "close",
            "tick_volume",
        ]
    ]