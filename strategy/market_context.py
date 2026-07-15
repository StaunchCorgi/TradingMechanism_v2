from strategy.swings import (
    detect_swings,
    filter_swings,
    classify_swings
)

from strategy.structure import (
    build_market_structure,
    detect_structure_events
)

from strategy.interaction import analyse_structure_interaction

from strategy.zones import build_zones

from strategy.price import get_current_price


def analyse_market_context(prices_4h):
    """
    Performs complete H4 market analysis.

    Returns a structured market context object that
    downstream modules (15M confirmation, execution,
    risk management) can consume.
    """

    # ----------------------------------
    # Current Price
    # ----------------------------------
    current_price = get_current_price(prices_4h)

    # ----------------------------------
    # Swing Analysis
    # ----------------------------------
    raw_swings = detect_swings(prices_4h)

    filtered_swings = filter_swings(raw_swings)

    classified_swings = classify_swings(filtered_swings)

    # ----------------------------------
    # Structure Events
    # ----------------------------------
    classified_swings, structure_events = detect_structure_events(
        classified_swings,
        prices_4h
    )

    # ----------------------------------
    # Zones
    # ----------------------------------
    zones = build_zones(
        prices_4h,
        classified_swings
    )

    # ----------------------------------
    # Market Structure
    # ----------------------------------
    structure = build_market_structure(
        swings=classified_swings,
        current_price=current_price,
        zones=zones
    )

    structure["events"] = structure_events

    # ----------------------------------
    # Structure Interaction
    # ----------------------------------
    structure["interaction"] = analyse_structure_interaction(
        structure
    )

    # ----------------------------------
    # Return Context
    # ----------------------------------
    return {
        "current_price": current_price,

        "raw_swings": raw_swings,

        "swings": classified_swings,

        "structure": structure
    }