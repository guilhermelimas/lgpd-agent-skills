import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

log = logging.getLogger("aulas")


def install(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def invalid(request: Request, exc: RequestValidationError):
        log.warning("invalid request path=%s errors=%s", request.url.path, exc.errors())
        fields = [".".join(map(str, e["loc"])) for e in exc.errors()]
        return JSONResponse({"error": "invalid", "fields": fields}, status_code=422)

    @app.exception_handler(Exception)
    async def crashed(request: Request, exc: Exception):
        log.error("unhandled path=%s type=%s", request.url.path, type(exc).__name__)
        return JSONResponse({"error": "internal"}, status_code=500)
