"""
Structure Interaction

Determines how the current price is interacting
with the active dealing range.
"""


def analyse_structure_interaction(structure, proximity=15):
    """
    Analyse price interaction with the current
    dealing range.

    Parameters
    ----------
    structure : dict
        Market structure object.

    proximity : float
        Distance (points) considered "near".

    Returns
    -------
    dict
    """

    current_price = structure["current_price"]

    dealing_range = structure["dealing_range"]

    high = dealing_range["high"]["price"]
    low = dealing_range["low"]["price"]
    equilibrium = dealing_range["equilibrium"]

    # ---------------------------------
    # Distances
    # ---------------------------------

    distance_to_high = abs(high - current_price)

    distance_to_low = abs(current_price - low)

    distance_to_eq = abs(current_price - equilibrium)

    # ---------------------------------
    # Interaction
    # ---------------------------------

    interaction = "Inside Range"

    if distance_to_low <= proximity:
        interaction = "Testing Structure Low"

    elif distance_to_high <= proximity:
        interaction = "Testing Structure High"

    elif distance_to_eq <= proximity:
        interaction = "Near Equilibrium"

    # ---------------------------------
    # Expected Direction
    # ---------------------------------

    if interaction == "Testing Structure Low":
        expectation = "Look for Longs"

    elif interaction == "Testing Structure High":
        expectation = "Look for Shorts"

    else:
        expectation = "Wait"

    return {

        "interaction": interaction,

        "expectation": expectation,

        "distance_to_low": round(distance_to_low, 2),

        "distance_to_high": round(distance_to_high, 2),

        "distance_to_equilibrium": round(distance_to_eq, 2)
    }