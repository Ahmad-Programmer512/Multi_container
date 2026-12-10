from fastapi import FastAPI
from database.database import Base, engine
from routes import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(crud.router)