from pydantic import BaseModel
from enum import Enum


class TipoMovimentacao(str, Enum):
    recebimento = "recebimento"
    armazenagem = "armazenagem"
    separacao = "separacao"
    expedicao = "expedicao"


class MovimentacaoCreate(BaseModel):
    lote_id: int
    tipo: TipoMovimentacao
    endereco: str | None = None