from datetime import datetime

import pandas as pd
from sqlalchemy.sql import text

from .pool import connection_pool


def get_symbol_data(symbol: str, start_date: datetime.date, end_date: datetime.date, columns: list = None):
    try:
        with connection_pool.connect() as conn:
            cols = ", ".join(columns) if columns else "*"
            query = text(f"SELECT {cols} FROM forex_tickdatas WHERE (symbol = :symbol OR symbol = :symbol_2) AND time BETWEEN :start_date AND :end_date;")
            df = pd.read_sql_query(query, conn, params={"symbol": symbol.lower(), "symbol_2": symbol.upper(), "start_date": start_date, "end_date": end_date})
            return df
    except Exception as e:
        print("Error -> ", e)