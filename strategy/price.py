def get_current_price(prices_4h):
    """
    Returns the latest closing price.
    """
    return prices_4h["close"].iloc[-1]