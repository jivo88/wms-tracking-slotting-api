from fastapi import FastAPI
from src.controllers import produtos_controller
from src.controllers import slotting_controller
from src.controllers import lote_controller
from src.controllers import recebimento_controller
from src.controllers import movimentacao_controller
from src.controllers import rastreabilidade_controller


app = FastAPI(title="Tracking API", version="1.0.0")

app.include_router(produtos_controller.router)
app.include_router(slotting_controller.router)
app.include_router(lote_controller.router)
app.include_router(recebimento_controller.router)
app.include_router(movimentacao_controller.router)
app.include_router(rastreabilidade_controller.router)

@app.get("/")
def home():
    return {"msg": "API rodando"}