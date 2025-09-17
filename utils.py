import datetime
import pandas as pd
from db.get_data import get_symbol_data
from models import Category, TradeDirection, SymbolRequest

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
    Category.ONE_SECOND:"1S",
}






def get_candle_data(
    symbol:str,
    request:SymbolRequest,
    pip_size:float=0.0001
):
    start_date = pd.to_datetime(request.start_date) - datetime.timedelta(hours=3)
    end_date = pd.to_datetime(request.end_date) - datetime.timedelta(hours=3)
    open_time = pd.to_datetime(request.open_time)
    close_time = pd.to_datetime(request.close_time)
    
    # Ensure timezone consistency - make them timezone-naive to match the dataframe
    if open_time.tz is not None:
        open_time = open_time.tz_localize(None)
    if close_time.tz is not None:
        close_time = close_time.tz_localize(None)
    
    df = get_symbol_data(
        symbol,
        start_date,
        end_date,
        columns=["time", "open", "high", "low", "close", "volume", "symbol"]
    )
    result = []
    if not df.empty:
        df['time'] = pd.to_datetime(df['time']) + datetime.timedelta(hours=3)
        # Ensure timezone consistency - make dataframe time column timezone-naive
        if df['time'].dt.tz is not None:
            df['time'] = df['time'].dt.tz_localize(None)
        df.set_index('time', inplace=True)

        # Resample data
        ohlc_dict = {
            'open': 'first',
            'high': 'max',
            'low': 'min',
            'close': 'last',
            'volume': 'sum'
        }
        grouped = df.resample(data_reshample_dict[request.timeline]).agg(ohlc_dict)

        grouped.reset_index(inplace=True)
        grouped.dropna(inplace=True)


        # Restrict to period between open_time and close_time
        trade_period = grouped[(grouped['time'] >= open_time) &
                            (grouped['time'] <= close_time)]

        mae = mfe = mae_pips = mfe_pips = None
        mae_time = mfe_time = None

        if not trade_period.empty:
            highs = trade_period[['time', 'high']]
            lows = trade_period[['time', 'low']]

            if request.direction == TradeDirection.long:  # long
                # Favorable = highest high
                mfe_row = highs.loc[highs['high'].idxmax()]
                mfe = mfe_row['high'] - request.open_price
                mfe_time = mfe_row['time']

                # Adverse = lowest low
                mae_row = lows.loc[lows['low'].idxmin()]
                mae = mae_row['low'] - request.open_price
                mae_time = mae_row['time']

            else:  # short
                # Favorable = lowest low
                mfe_row = lows.loc[lows['low'].idxmin()]
                mfe = request.open_price - mfe_row['low']
                mfe_time = mfe_row['time']

                # Adverse = highest high
                mae_row = highs.loc[highs['high'].idxmax()]
                mae = request.open_price - mae_row['high']
                mae_time = mae_row['time']

            # Convert to pips
            mfe_pips = mfe / pip_size
            mae_pips = mae / pip_size

            result = grouped.to_dict('records')
            return {
                "candles": result,
                "mae": mae,
                "mfe": mfe,
                "mae_time": mae_time,
                "mfe_time": mfe_time,
                "mae_pips": mae_pips,
                "mfe_pips": mfe_pips,
                "direction": request.direction
            }
    else:
        return []