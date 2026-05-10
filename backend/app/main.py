from fastapi import FastAPI
from .api import server

app = FastAPI()
app.include_router(server.router, prefix="/api")
