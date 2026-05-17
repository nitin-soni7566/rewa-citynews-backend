from fastapi import FastAPI
from app.api.routers.v1 import home


app = FastAPI(title="Rewa City News", description="Rewa City News API", version="1.0.0")


app.include_router(home.router)