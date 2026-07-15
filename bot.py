import MetaTrader5 as mt5

from config.settings import connect_mt5
from data.market_data import fetch_data
from strategy.market_context import analyse_market_context


def print_market_context(context):
    """
    Prints a summary of the H4 market context.
    """

    structure = context["structure"]
    dealing_range = structure["dealing_range"]
    interaction = structure["interaction"]

    print("\n===== MARKET CONTEXT =====")

    print(f"Current Price    : {context['current_price']}")
    print(f"Swings Found     : {len(context['raw_swings'])}")
    print(f"Filtered Swings  : {len(context['swings'])}")

    print("\nLatest Swings:")

    for swing in context["swings"][-10:]:

        print(
            f"{swing['time']} | "
            f"{swing['type'].upper():4} | "
            f"{swing['price']:.3f} | "
            f"{swing['label']}"
        )

    print("\n===== DEALING RANGE =====")

    print(f"High         : {dealing_range['high']['price']:.3f}")
    print(f"Low          : {dealing_range['low']['price']:.3f}")
    print(f"Equilibrium  : {dealing_range['equilibrium']:.3f}")
    print(f"Range        : {dealing_range['range']:.3f}")
    print(f"Location     : {dealing_range['location']}")

    print("\n===== STRUCTURE INTERACTION =====")

    print(f"Interaction  : {interaction['interaction']}")
    print(f"Expectation  : {interaction['expectation']}")
    print(f"To Low       : {interaction['distance_to_low']:.2f}")
    print(f"To High      : {interaction['distance_to_high']:.2f}")
    print(f"To EQ        : {interaction['distance_to_equilibrium']:.2f}")

    print("\n===== STRUCTURE EVENTS =====")

    events = structure.get("events", [])

    if not events:
        print("None")

    else:
        for event in events[-5:]:

            print(
                f"{event['time']} | "
                f"{event['direction'].upper()} "
                f"{event['event']} | "
                f"Level: {event['broken_level']:.3f}"
            )

    print("\n===== ZONES =====")

    zones = structure["zones"]

    if not zones:
        print("No zones detected")

    else:
        for zone in zones[-5:]:

            print(
                f"{zone['type'].upper():7} | "
                f"{zone['low']:.3f} - {zone['high']:.3f} | "
                f"{zone['status']}"
            )

    print("====================================")


def run_bot():

    # Connect to MT5
    if not connect_mt5():
        return

    # Fetch H4 data
    data_4h = fetch_data(
        "XAUUSDm",
        "H4",
        500
    )

    # Analyse market
    context = analyse_market_context(data_4h)

    # Display analysis
    print_market_context(context)


if __name__ == "__main__":
    run_bot()