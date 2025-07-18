from fastapi import FastAPI
from upload_service.app.api import upload

app = FastAPI(title='Upload Service')

app.include_router(upload.router, prefix='/upload', tags=['upload'])