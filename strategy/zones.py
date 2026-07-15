"""
Zone Detection

Detects:
- Supply Zones
- Demand Zones

Current Version:
- Finds impulsive origin candles

Future:
- Freshness
- Mitigation
- Strength
- HTF/LTF alignment
"""

def build_zones(prices_4h, swings):
    """
    Builds supply and demand zones from structural legs.
    """

    legs = build_legs(swings)

    zones = []

    for leg in legs:

        origin = identify_leg_origin(
            prices_4h,
            leg
        )

        if origin is None:
            continue

        zone = create_zone(
            origin,
            leg
        )

        if validate_zone(
            zone,
            prices_4h
        ):
            zones.append(zone)

    update_zone_status(
        zones,
        prices_4h
    )

    return zones

def build_legs(swings):
    """
    Converts consecutive swings into structural legs.
    """

    legs = []

    for i in range(len(swings)-1):

        start = swings[i]
        end = swings[i+1]

        if start["type"] == end["type"]:
            continue

        direction = "bullish"

        if end["price"] < start["price"]:
            direction = "bearish"

        legs.append({

            "start": start,

            "end": end,

            "direction": direction

        })

    return legs

def identify_leg_origin(prices_4h, leg):
    """
    Finds the last opposite candle before expansion.
    """

    opens = prices_4h["open"].values
    closes = prices_4h["close"].values
    highs = prices_4h["high"].values
    lows = prices_4h["low"].values
    times = prices_4h.index

    start = leg["start"]["index"]
    end = leg["end"]["index"]

    if leg["direction"] == "bullish":

        for i in range(end, start-1, -1):

            if closes[i] < opens[i]:

                return {

                    "index": i,

                    "time": times[i],

                    "open": opens[i],

                    "close": closes[i],

                    "high": highs[i],

                    "low": lows[i]

                }

    else:

        for i in range(end, start-1, -1):

            if closes[i] > opens[i]:

                return {

                    "index": i,

                    "time": times[i],

                    "open": opens[i],

                    "close": closes[i],

                    "high": highs[i],

                    "low": lows[i]

                }

    return None

def create_zone(origin, leg):
    """
    Converts the origin candle into a supply/demand zone.
    """

    zone_type = "demand"

    if leg["direction"] == "bearish":
        zone_type = "supply"

    return {

        "type": zone_type,

        "origin_time": origin["time"],

        "origin_index": origin["index"],

        "high": origin["high"],

        "low": origin["low"],

        "mid": (origin["high"] + origin["low"]) / 2,

        "leg": leg,

        "status": "active",

        "mitigated": False,

        "broken": False,

        "retests": 0
    }

def validate_zone(zone, prices_4h):
    """
    Reject weak zones.
    """

    size = zone["high"] - zone["low"]

    if size <= 0:
        return False

    return True

def update_zone_status(zones, prices_4h):
    """
    Updates mitigation/broken state.
    """

    highs = prices_4h["high"].values
    lows = prices_4h["low"].values

    for zone in zones:

        start = zone["origin_index"]

        for i in range(start+1, len(prices_4h)):

            if zone["type"] == "demand":

                if lows[i] <= zone["high"]:
                    zone["mitigated"] = True

                if lows[i] < zone["low"]:
                    zone["broken"] = True
                    zone["status"] = "broken"
                    break

            else:

                if highs[i] >= zone["low"]:
                    zone["mitigated"] = True

                if highs[i] > zone["high"]:
                    zone["broken"] = True
                    zone["status"] = "broken"
                    break