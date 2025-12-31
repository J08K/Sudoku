from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logging import setup_logging
from app.api.health import router as health_router
from app.api.sudoku import router as sudoku_router

setup_logging()

app = FastAPI(
    debug=settings.debug,
)

origins = [
    orig.strip()
    for orig in settings.cors_origins.split(",") 
    if orig.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(sudoku_router)