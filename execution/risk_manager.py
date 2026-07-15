# Detects POIs with BOS, flip zones, momentum

def calculate_position_size(account_balance, stop_loss_pips):
    risk_percent = 0.01
    risk_amount = account_balance * risk_percent
    lot_size = risk_amount / stop_loss_pips
    return round(lot_size, 2)
