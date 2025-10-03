# backend/tests/mock_metatrader5.py

# Constants
TIMEFRAME_M1 = 1
TRADE_ACTION_DEAL = 1
ORDER_TYPE_BUY = 0
ORDER_TYPE_SELL = 1
ORDER_TIME_GTC = 1
ORDER_FILLING_IOC = 2
TRADE_RETCODE_DONE = 10009

def initialize(*args, **kwargs):
    return True

def login(*args, **kwargs):
    return True

def terminal_info(*args, **kwargs):
    return True

def copy_rates_from_pos(*args, **kwargs):
    return [
        {'time': 1672531140, 'open': 12340.0, 'high': 12341.0, 'low': 12339.0, 'close': 12340.5, 'tick_volume': 100, 'spread': 5, 'real_volume': 1000},
        {'time': 1672531200, 'open': 12340.5, 'high': 12343.0, 'low': 12340.0, 'close': 12342.0, 'tick_volume': 120, 'spread': 5, 'real_volume': 1200},
    ]

def symbol_info_tick(*args, **kwargs):
    class Tick:
        def __init__(self, ask, bid, last, volume, time):
            self.ask = ask
            self.bid = bid
            self.last = last
            self.volume = volume
            self.time = time

    return Tick(
        ask=12345.6,
        bid=12340.0,
        last=12342.0,
        volume=10.0,
        time=1672531200
    )


def order_send(*args, **kwargs):
    class Result:
        def __init__(self):
            self.retcode = TRADE_RETCODE_DONE
            self.comment = "Done"
            self.order = 12345
    return Result()

def positions_get(*args, **kwargs):
    return []

def shutdown(*args, **kwargs):
    return True
