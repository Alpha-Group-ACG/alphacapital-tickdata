from datetime import datetime
from fastapi import APIRouter, Depends, Query, Request, status

from auth import authenticate
from models import Category
from utils import get_candle_data



symbol_router = APIRouter(
    prefix="/api",
    tags=["Symbols APIs"]
)


@symbol_router.get("/test", dependencies=[Depends(authenticate)], status_code=status.HTTP_200_OK)
async def Intial_Router_View(request:Request):
    return {
        "message":"CRM Router Working!"
    }

@symbol_router.get("/symbol/{symbol}",  dependencies=[Depends(authenticate)], status_code=status.HTTP_200_OK)
async def get_symbol_data(request: Request, symbol:str, start_date: datetime = Query(default=None),
                         end_date: datetime = Query(default=None), timeline:Category=Query(..., description="Select a timeline")):
    data = get_candle_data(timeline, symbol, start_date, end_date)
    return list(data)
