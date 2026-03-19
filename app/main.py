from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from app.routes.image_routes import router as image_router

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(image_router)

@app.get("/")
def home():
    return FileResponse("app/static/index.html")