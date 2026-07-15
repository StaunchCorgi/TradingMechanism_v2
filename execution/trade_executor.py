# handles orders, confirmation and loggingimport MetaTrader5 as mt5
import MetaTrader5 as mt5

def execute_trade(symbol, entry_price, sl_price, tp_price, lot_size, direction):
    """
    Sends a market order to MT5 with SL and TP.
    """
    trade_type = mt5.ORDER_TYPE_BUY if direction == "buy" else mt5.ORDER_TYPE_SELL
    deviation = 10  # allowed slippage

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot_size,
        "type": trade_type,
        "price": mt5.symbol_info_tick(symbol).ask if direction == "buy" else mt5.symbol_info_tick(symbol).bid,
        "sl": sl_price,
        "tp": tp_price,
        "deviation": deviation,
        "magic": 123456,
        "comment": "AutoTrade",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)
    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"[ERROR] Trade failed: {result.retcode}")
    else:
        print(f"[EXECUTED] {direction.upper()} trade placed at {entry_price}, SL: {sl_price}, TP: {tp_price}")