from pydantic import BaseModel

class MovimentacaoCreate(BaseModel):
    lote_id: int
    tipo: str
    endereco: str | None = None