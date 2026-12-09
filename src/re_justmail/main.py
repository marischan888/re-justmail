import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Response

from re_justmail.configuration import ConfigError, get_settings

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app.state.settings = get_settings()
    except ConfigError as exc:
        logger.critical("Invalid startup configuration: %s", exc)
        raise SystemExit(1) from exc
    ## await db connection

    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health_check")
async def health_check() -> Response:
    return Response(status_code=200)
