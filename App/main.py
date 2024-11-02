from fastapi import FastAPI, status
from Database.database import database
from fastapi.middleware.cors import CORSMiddleware
from Database.create_tables import create_not_existence_tables, create_super_admin
from Routers import user, auth, qr, template, message, file, pan, financials
from Database.Models.roots import RootResponseModel
from fastapi import FastAPI
import time, sentry_sdk
from contextlib import asynccontextmanager
from Helper.env import envVars


API_VERSION = "0.1.0"

origins = ["http://localhost:3000", "https://wapi-tps.vercel.app"]


@asynccontextmanager
async def lifespan(wapi: FastAPI):
    if database.is_closed():
        database.connect()
    create_not_existence_tables()
    create_super_admin()
    yield
    if not database.is_closed():
        database.close()


sentry_sdk.init(
    dsn=envVars.SENTRY_ENDPOINT,
    environment=envVars.WAPI_BACKEND_ENV,
    traces_sample_rate=1.0,
    profiles_sample_rate=1.0,
)

wapi = FastAPI(lifespan=lifespan)

wapi.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    # allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@wapi.middleware("http")
async def add_process_time_header(request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(f"{process_time:0.4f} sec")
    return response


@wapi.get("/", status_code=status.HTTP_200_OK, response_model=RootResponseModel)
def root():
    return RootResponseModel(wapi=API_VERSION)


wapi.include_router(auth.router)
wapi.include_router(user.router)
wapi.include_router(template.router)
wapi.include_router(message.router)
wapi.include_router(qr.router)
wapi.include_router(file.router)
wapi.include_router(pan.router)
wapi.include_router(financials.router)
