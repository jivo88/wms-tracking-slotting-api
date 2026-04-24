from fastapi import FastAPI
from src.controllers import produtos_controller
from src.controllers import slotting_controller

app = FastAPI(title="Tracking API", version="1.0.0")

app.include_router(produtos_controller.router)
app.include_router(slotting_controller.router)

@app.get("/")
def home():
    return {"msg": "API rodando"}