from enum import Enum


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