from fastapi import FastAPI
from core.config import settings

app = FastAPI(title=settings.project_name, description=settings.project_description, version=settings.project_version)

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}