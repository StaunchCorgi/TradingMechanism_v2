def assess_entry_opportunity(prices_15m, pois, rr_ratio=3, buffer=1.0, debug=False):
    close = prices_15m['close']
    high = prices_15m['high']
    low = prices_15m['low']
    open_ = prices_15m['open']
    index = prices_15m.index

    for poi in pois:
        zone_price = poi['origin_price']
        zone_type = poi['zone_type']

        if debug:
            print(f"\n[DEBUG] Checking POI: {zone_type.upper()} at {zone_price}")
            print("Last 3 15M candles:")
            for i in range(len(prices_15m) - 3, len(prices_15m)):
                print(f"→ [{index[i]}] O:{open_.iloc[i]} H:{high.iloc[i]} L:{low.iloc[i]} C:{close.iloc[i]}")

        for i in range(len(prices_15m) - 3, len(prices_15m)):
            if zone_type == "demand" and low.iloc[i] <= zone_price + buffer:
                if close.iloc[i] > high.iloc[i - 1]:
                    entry_price = close.iloc[i]
                    sl_price = low.iloc[i] - buffer
                    tp_price = entry_price + (entry_price - sl_price) * rr_ratio
                    if debug:
                        print(f"[ENTRY FOUND] Bullish shift on {index[i]}")
                    return entry_price, sl_price, tp_price

            elif zone_type == "supply" and high.iloc[i] >= zone_price - buffer:
                if close.iloc[i] < low.iloc[i - 1]:
                    entry_price = close.iloc[i]
                    sl_price = high.iloc[i] + buffer
                    tp_price = entry_price - (sl_price - entry_price) * rr_ratio
                    if debug:
                        print(f"[ENTRY FOUND] Bearish shift on {index[i]}")
                    return entry_price, sl_price, tp_price

        if debug:
            print(f"[DEBUG] No signal at POI near {zone_price}")

    if debug:
        print("[INFO] No valid entry confirmed across POIs")
    return None, None, None