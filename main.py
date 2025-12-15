from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.utils.init_db import create_db_tables
from app.router.auth_router import authRouter
from app.router.user_router import userRouter


@asynccontextmanager
async def lifespan(app: FastAPI):
    # on AppStarted
    create_db_tables()
    yield
    # on AppClosing


app = FastAPI(lifespan=lifespan)
app.include_router(authRouter, tags=["Auth"], prefix="/auth")
app.include_router(userRouter, tags=["User"], prefix="/user")
