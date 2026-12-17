from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.auth_routes import router as auth_router
from app.api.chat_routes import router as chat_router
from app.api.routes import router
from app.config import ALLOWED_ORIGINS, API_VERSION
from app.errors import AppError

app = FastAPI(
    title="Intelligent Career Mobility API",
    version=API_VERSION,
    description="Career pathway recommendations with transparent constraints and search.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(auth_router)
app.include_router(chat_router)


@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    content = {"error": exc.code, "detail": exc.message}
    if exc.detail:
        content["context"] = exc.detail
    return JSONResponse(status_code=exc.status_code, content=content)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    errors = jsonable_encoder(exc.errors())
    details = []
    for error in errors[:5]:
        location = ".".join(
            str(part) for part in error.get("loc", [])
            if part not in {"body", "query", "path", "header", "cookie"}
        )
        message = str(error.get("msg", "Invalid value"))
        details.append(f"{location}: {message}" if location else message)
    summary = "; ".join(details)
    if len(errors) > 5:
        summary = f"{summary}; and {len(errors) - 5} more"
    return JSONResponse(
        status_code=422,
        content={
            "error": "validation_error",
            "detail": summary or "Request failed validation.",
            "errors": errors,
        },
    )
