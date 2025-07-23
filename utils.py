import datetime
import requests
import pandas as pd
from db.get_data import get_symbol_data
from models import Category

data_reshample_dict = {
    Category.ONE_MINUTE:"1T",
    Category.FIVE_MINUTE:"5T",
    Category.FIFTEEN_MINUTE:"15T",
    Category.THIRTY_MINUTE:"30T",
    Category.ONE_HOUR:"1h",
    Category.THREE_HOUR:"3h",
    Category.SIX_HOUR:"6h",
    Category.TWEELVE_HOUR:"12h",
    Category.ONE_DAY:"1D",
    Category.WEEKLY:"1W",
    Category.MONTHLY:"1M",
    Category.THREE_MONTH:"3M",
    Category.SIX_MONTH:"6M",
    Category.ONE_YEAR:"1Y",
}






def get_candle_data(timeline,symbol, start_date, end_date):
    start_date = pd.to_datetime(start_date) - datetime.timedelta(hours=3)
    end_date = pd.to_datetime(end_date) - datetime.timedelta(hours=3)
    df = get_symbol_data(symbol, start_date, end_date, columns=["time", "open", "high", "low", "close", "volume"])
    result = []
    if not df.empty:
        df['time'] = pd.to_datetime(df['time']) + datetime.timedelta(hours=3)
        df.set_index('time', inplace=True)

        # Resample to 5-hour intervals with OHLC (Open-High-Low-Close) aggregation
        ohlc_dict = {
            'open': 'first',
            'high': 'max',
            'low': 'min',
            'close': 'last',
            'volume': 'sum'
        }
        # Group by 5-hour intervals
        grouped = df.resample(data_reshample_dict[timeline]).agg(ohlc_dict)

        # Reset index to make 'date' a column again
        grouped.reset_index(inplace=True)
        grouped.dropna(inplace=True)
        # Convert to list of dictionaries (if needed)
        grouped.sort_values(by='time', inplace=True)
        result = grouped.to_dict('records')
        return result
    else:
        return []
