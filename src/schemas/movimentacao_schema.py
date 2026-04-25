from pydantic import BaseModel
from typing import Literal


class MovimentacaoCreate(BaseModel):
    lote_id: int
    tipo: Literal["recebimento", "armazenagem", "separacao", "expedicao"]
    endereco: str | None = None