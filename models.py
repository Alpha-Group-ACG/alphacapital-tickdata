from datetime import datetime
from enum import Enum

from fastapi import Query
from pydantic import BaseModel
from typing import Optional



class Category(str, Enum):
    MONTHLY = "monthly"
    WEEKLY = "weekly"
    ONE_HOUR = "one_hour"
    THREE_HOUR = "three_hour"
    SIX_HOUR = "six_hour"
    TWEELVE_HOUR = "tweelve_hour"
    ONE_MINUTE = "one_minute"
    FIVE_MINUTE = "five_minute"
    FIFTEEN_MINUTE = "fifteen_minute"
    THIRTY_MINUTE = "thirty_minute"
    ONE_DAY = "one_day"
    THREE_MONTH = "three_month"
    SIX_MONTH = "six_month"
    ONE_YEAR = "one_year"
    ONE_SECOND = "one_second"

class TradeDirection(str, Enum):
    long = "long"
    short = "short"

class SymbolRequest(BaseModel):
    start_date: Optional[datetime] = Query(None) 
    end_date: Optional[datetime] = Query(None)
    open_time: Optional[datetime] = Query(None)
    close_time: Optional[datetime] = Query(None)
    open_price: Optional[float] = Query(None)
    close_price: Optional[float] = Query(None) 
    timeline: Category = Query(...)
    direction: Optional[TradeDirection] = Query(TradeDirection.long)