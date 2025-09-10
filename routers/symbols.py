from datetime import datetime
from fastapi import APIRouter, Depends, Query, Request, status

from auth import authenticate
from models import Category, SymbolRequest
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


@symbol_router.post("/symbol/{symbol}",  dependencies=[Depends(authenticate)], status_code=status.HTTP_200_OK)
async def get_symbol_data(symbol:str, request:SymbolRequest):
    data = get_candle_data(symbol, request)
    return data
