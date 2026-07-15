def identify_pois(prices_4h, lookback=3):
    """
    Identifies high-probability POIs based on Break of Structure events.
    """
    bos_pois = []

    highs = prices_4h['high'].values
    lows = prices_4h['low'].values
    closes = prices_4h['close'].values
    opens = prices_4h['open'].values
    volume = prices_4h['tick_volume'].values
    times = prices_4h.index

    for i in range(lookback, len(prices_4h) - lookback - 20):
        is_swing_high = highs[i] > max(highs[i - lookback:i]) and highs[i] > max(highs[i + 1:i + lookback + 1])
        is_swing_low = lows[i] < min(lows[i - lookback:i]) and lows[i] < min(lows[i + 1:i + lookback + 1])

        if not (is_swing_high or is_swing_low):
            continue

        swing_level = highs[i] if is_swing_high else lows[i]

        for j in range(i + 1, i + 20):
            if j >= len(prices_4h):
                break

            if is_swing_high and closes[j] > highs[i]:
                bos_type = "bullish"
                origin_price = lows[j - 1]
                zone_type = "demand"
            elif is_swing_low and closes[j] < lows[i]:
                bos_type = "bearish"
                origin_price = highs[j - 1]
                zone_type = "supply"
            else:
                continue

            impulse_range = abs(closes[j - 1] - opens[j - 1])
            candle_vol = volume[j - 1]
            score = impulse_range * candle_vol

            bos_pois.append({
                "bos_type": bos_type,
                "broken_level": swing_level,
                "origin_time": times[j - 1],
                "origin_price": origin_price,
                "zone_type": zone_type,
                "score": score
            })
            break  # Stop at first confirmed BOS per swing

    # ✅ Only sort if list is populated
    if bos_pois:
        bos_pois = sorted(bos_pois, key=lambda x: x['score'], reverse=True)
        return bos_pois[:2]  # Limit to top 2 POIs
    else:
        return []