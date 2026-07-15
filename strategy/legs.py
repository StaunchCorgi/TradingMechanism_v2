"""
strategy/legs.py

Builds structural legs from classified swings.
"""


def identify_structural_legs(swings):

    legs = []

    if len(swings) < 2:
        return legs

    for i in range(1, len(swings)):

        start = swings[i - 1]
        end = swings[i]

        # Ignore same-type swings (High->High or Low->Low)
        if start["type"] == end["type"]:
            continue

        direction = "bullish"

        if start["type"] == "high":
            direction = "bearish"

        leg = {

            "start": start,

            "end": end,

            "direction": direction,

            "distance": abs(
                end["price"] - start["price"]
            ),

            "start_time": start["time"],

            "end_time": end["time"],

            "validated": False
        }

        legs.append(leg)

    return legs