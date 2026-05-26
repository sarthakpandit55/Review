from fastapi import FastAPI
from database import Base, engine
from model.product_model import Base
from routes.product_route import router as product_route

app = FastAPI()

Base.metadata.create_all(engine)

app.include_router(product_route, prefix="/product")