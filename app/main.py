from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes import tasks

app = FastAPI(title="Task API")

Base.metadata.create_all(bind=engine)

app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Task API running"}