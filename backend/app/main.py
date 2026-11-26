from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import ALLOWED_ORIGINS
from app.inference.engine import engine
from app.api.routes import system, prediction

@asynccontextmanager
async def lifespan(app: FastAPI):
    engine.load()
    yield

app = FastAPI(title='SmokeAlert API', version='1.0.0', lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=ALLOWED_ORIGINS, allow_methods=['GET','POST'], allow_headers=['Content-Type'])
app.include_router(system.router)
app.include_router(prediction.router)
