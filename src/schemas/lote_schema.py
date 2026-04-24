from pydantic import BaseModel

class LoteCreate(BaseModel):
    numero_lote: str
    validade: str
    produto_id: int