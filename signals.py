import pandas as pd


def simple_growth_signal(klines_data):
    df = pd.DataFrame(klines_data, columns=[
        'timestamp', 'open', 'high', 'low', 'close', 'volume',
        '_1', '_2', '_3', '_4', '_5', '_6'
    ])
    df['close'] = df['close'].astype(float)
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')

    last_3 = df['close'].iloc[-3:]
    return last_3.is_monotonic_increasing
