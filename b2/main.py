from fastapi import FastAPI

from database import Base
from database import engine

from routers.classroom import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Classroom Student API"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Classroom Student API"
    }