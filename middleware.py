from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import Response, JSONResponse
from fastapi import Request, status


class SnapshotMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        if request.url.path.startswith("/api"):
            try:
                response = await call_next(request)
                return response
            except Exception as e:
                return JSONResponse(
                    content={"error": {"message": f"Request Error! -> {e}"}},
                    status_code=status.HTTP_400_BAD_REQUEST
                )
        response = await call_next(request)
        return response