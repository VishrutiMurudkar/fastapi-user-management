from .applications import router as application_router
from fastapi import FastAPI
from .database import engine
from . import models
from .users import router as user_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)
app.include_router(application_router)

@app.get("/")
def read_root():
    return {"message": "Backend is running successfully"}
