# MT5 connection settings, account risk settings
import MetaTrader5 as mt5
def connect_mt5():
    if not mt5.initialize():
        print("MT5 initialization failed")
        print(f"Error code: {mt5.last_error()}")
        return False
    
    account_info = mt5.account_info()
    if account_info is None:
        print("Failed to get account info")
        mt5.shutdown()
        return False
    
    print(f"Connected to MT5 account #{account_info.login} with balance: {account_info.balance}")
    return True


