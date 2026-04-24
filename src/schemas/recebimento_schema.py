from pydantic import BaseModel

class RecebimentoCreate(BaseModel):
    produto_id: int
    numero_lote: str
    validade: str