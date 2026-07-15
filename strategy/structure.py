"""
strategy/structure.py

Market Structure Engine

Current Version:
- Builds internal market structure
- Calculates dealing range
- Determines premium/discount location

Future Versions:
- External structure
- Protected highs/lows
- BOS
- CHoCH
- Liquidity sweeps
"""


def build_market_structure(swings, current_price, zones):
    """
    Builds a structured representation of the market.

    Parameters
    ----------
    swings : list
        Classified swing list.

    current_price : float
        Latest market price.

    Returns
    -------
    dict
        Market Structure Object
    """

    highs = [s for s in swings if s["type"] == "high"]
    lows = [s for s in swings if s["type"] == "low"]

    latest_high = highs[-1] if highs else None
    latest_low = lows[-1] if lows else None

    dealing_range = calculate_dealing_range(
        latest_high,
        latest_low,
        current_price
    )

    structure = {

        "current_price": current_price,

        # -------------------------
        # INTERNAL STRUCTURE
        # -------------------------
        "internal": {

            "trend": None,

            "latest_high": latest_high,

            "latest_low": latest_low,

            "highs": highs,

            "lows": lows,

            "swings": swings,

            "bos": [],

            "choch": []
        },

        # -------------------------
        # EXTERNAL STRUCTURE
        # (Future)
        # -------------------------
        "external": {

            "trend": None,

            "high": None,

            "low": None,

            "protected_high": None,

            "protected_low": None
        },

        # -------------------------
        # DEALING RANGE
        # -------------------------
        "dealing_range": dealing_range,

        "zones": zones if zones else {
        "supply": [],
        "demand": []
    }
    }

    return structure


"""
Structure Event Detection

Detects:
- Bullish BOS
- Bearish BOS

Future:
- CHoCH
- MSS
- Liquidity Sweeps
"""


def detect_structure_events(swings, prices_4h):
    """
    Detect structure events by checking if price closes beyond
    confirmed swing highs/lows.

    Parameters
    ----------
    swings : list
        Classified swings.

    prices_4h : DataFrame
        H4 OHLC data.

    Returns
    -------
    tuple
        (updated_swings, structure_events)
    """

    closes = prices_4h["close"].values
    times = prices_4h.index

    structure_events = []

    # Reset flags
    for swing in swings:
        swing["broken"] = False
        swing["broken_time"] = None
        swing["broken_price"] = None

    # -------------------------------------------------
    # Scan each swing
    # -------------------------------------------------

    for swing in swings:

        swing_index = swing["index"]
        swing_price = swing["price"]

        # Only look AFTER the swing formed
        for i in range(swing_index + 1, len(prices_4h)):

            # -----------------------------------------
            # Bullish BOS
            # -----------------------------------------
            if (
                swing["type"] == "high"
                and closes[i] > swing_price
            ):

                swing["broken"] = True
                swing["broken_time"] = times[i]
                swing["broken_price"] = closes[i]

                event = {

                    "event": "BOS",

                    "direction": "bullish",

                    "time": times[i],

                    "index": i,

                    "broken_level": swing_price,

                    "close": closes[i],

                    "swing": swing
                }

                structure_events.append(event)

                break

            # -----------------------------------------
            # Bearish BOS
            # -----------------------------------------
            elif (
                swing["type"] == "low"
                and closes[i] < swing_price
            ):

                swing["broken"] = True
                swing["broken_time"] = times[i]
                swing["broken_price"] = closes[i]

                event = {

                    "event": "BOS",

                    "direction": "bearish",

                    "time": times[i],

                    "index": i,

                    "broken_level": swing_price,

                    "close": closes[i],

                    "swing": swing
                }

                structure_events.append(event)

                break

    # Sort chronologically
    structure_events.sort(key=lambda x: x["index"])

    return swings, structure_events

def calculate_dealing_range(latest_high, latest_low, current_price):
    """
    Calculates the active dealing range.
    """

    if latest_high is None or latest_low is None:
        return None

    high_price = latest_high["price"]
    low_price = latest_low["price"]

    range_size = high_price - low_price

    equilibrium = low_price + (range_size / 2)

    location = determine_market_location(
        current_price,
        equilibrium
    )

    return {

        "high": latest_high,

        "low": latest_low,

        "range": range_size,

        "equilibrium": equilibrium,

        "premium": (
            equilibrium,
            high_price
        ),

        "discount": (
            low_price,
            equilibrium
        ),

        "location": location
    }


def determine_market_location(current_price, equilibrium):
    """
    Determines whether price is trading
    in Premium, Discount or at Equilibrium.
    """

    tolerance = 0.50

    if abs(current_price - equilibrium) <= tolerance:
        return "Equilibrium"

    if current_price > equilibrium:
        return "Premium"

    return "Discount"