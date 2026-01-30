from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Real-Time Fraud Detection Engine",
    version="1.0"
)

app.include_router(router)
