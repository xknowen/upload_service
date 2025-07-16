from fastapi import FastAPI
from app.routes import upload

app = FastAPI(title='Upload Service')

app.include_router(upload.router, prefix='/upload', tags=['upload'])