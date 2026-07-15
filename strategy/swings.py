def detect_swings(prices_4h, lookback=7):

    highs = prices_4h["high"].values
    lows = prices_4h["low"].values
    times = prices_4h.index

    swings = []

    for i in range(lookback, len(prices_4h) - lookback):

        is_high = (
            highs[i] > max(highs[i-lookback:i]) and
            highs[i] > max(highs[i+1:i+lookback+1])
        )

        is_low = (
            lows[i] < min(lows[i-lookback:i]) and
            lows[i] < min(lows[i+1:i+lookback+1])
        )

        if is_high:
            swings.append({
                "type": "high",
                "price": highs[i],
                "time": times[i],
                "index": i,
                "label":None,
                "broken":False,
                "structure":None
            })

        elif is_low:
            swings.append({
                "type": "low",
                "price": lows[i],
                "time": times[i],
                "index": i,
                "label":None,
                "broken":False,
                "structure":None
            })


    return swings

def filter_swings(swings):
    """
    Removes consecutive swing highs/lows.

    - Keeps the highest of consecutive highs.
    - Keeps the lowest of consecutive lows.
    """

    if not swings:
        return []

    filtered = [swings[0]]

    for swing in swings[1:]:
 
        last = filtered[-1]

        # Different type? Keep it.
        if swing["type"] != last["type"]:
            filtered.append(swing)
            continue

        # Two highs in a row
        if swing["type"] == "high":

            if swing["price"] > last["price"]:
                filtered[-1] = swing

        # Two lows in a row
        else:

            if swing["price"] < last["price"]:
                filtered[-1] = swing

    return filtered

def classify_swings(swings):
    """
    Classifies each swing as:

    HH = Higher High
    LH = Lower High
    HL = Higher Low
    LL = Lower Low

    The first high and first low cannot be classified because
    there is no previous swing of the same type.
    """

    last_high = None
    last_low = None

    tolerance = 0.5  # Price difference considered "equal"

    for swing in swings:

        # ---------- HIGH ----------
        if swing["type"] == "high":

            if last_high is None:
                swing["label"] = None
            else:
                diff = swing["price"] - last_high["price"]

                if diff > tolerance:
                    swing["label"] = "HH"

                elif diff < -tolerance:
                    swing["label"] = "LH"

                else:
                    swing["label"] = "EQH"

            last_high = swing

        # ---------- LOW ----------
        elif swing["type"] == "low":

            if last_low is None:
                swing["label"] = None
            else:
                diff = swing["price"] - last_low["price"]

                if diff > tolerance:
                    swing["label"] = "HL"

                elif diff < -tolerance:
                    swing["label"] = "LL"

                else:
                    swing["label"] = "EQL"

            last_low = swing

    return swings