import uvicorn
from fastapi import FastAPI, status
from fastapi.openapi.utils import get_openapi
from fastapi.middleware.cors import CORSMiddleware

from routers.symbols import symbol_router
from middleware import SnapshotMiddleware

from auth import lifespan



app = FastAPI(lifespan=lifespan)

app.include_router(router=symbol_router)

def custom_openapi():
    openapi_schema = get_openapi(
        title="Alpha Traders FastApi Wrapper",
        version="1.0.0",
        description="A Simple Wrapper To Fetch Symbols Live Data",
        routes=app.routes,
    )
    return openapi_schema

app.openapi=custom_openapi

origins = [
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(SnapshotMiddleware)


@app.get("/", status_code=status.HTTP_200_OK)
async def initial_check():
    return {
        "message":"Server Running!"
    }


if __name__ == "__main__":
    uvicorn.run(app="main:app", host="0.0.0.0", port=9000, reload=True)