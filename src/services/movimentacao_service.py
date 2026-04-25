from sqlalchemy.orm import Session
from fastapi import HTTPException

from src.repositories.movimentacao_repository import criar_movimentacao
from src.models.lote import Lote
from src.models.movimentacao import Movimentacao


TIPOS_VALIDOS = ["recebimento", "armazenagem", "separacao", "expedicao"]


def movimentar_lote(db: Session, lote_id: int, tipo: str, endereco: str = None):

    if tipo not in TIPOS_VALIDOS:
        raise HTTPException(status_code=400, detail="Tipo de movimentação inválido")

    lote = db.query(Lote).filter(Lote.id == lote_id).first()
    if not lote:
        raise HTTPException(status_code=404, detail="Lote não encontrado")

    movimentacoes = db.query(Movimentacao).filter(Movimentacao.lote_id == lote_id).all()
    tipos_realizados = [m.tipo for m in movimentacoes]

    if tipo == "armazenagem" and "recebimento" not in tipos_realizados:
        raise HTTPException(status_code=400, detail="Lote precisa ser recebido antes de armazenar")

    if tipo == "separacao" and "armazenagem" not in tipos_realizados:
        raise HTTPException(status_code=400, detail="Lote precisa estar armazenado antes da separação")

    if tipo == "expedicao" and "separacao" not in tipos_realizados:
        raise HTTPException(status_code=400, detail="Lote precisa ser separado antes da expedição")

    mov = criar_movimentacao(db, lote_id, tipo, endereco)

    return {
        "status": "sucesso",
        "dados": {
            "id": mov.id,
            "tipo": mov.tipo,
            "endereco": mov.endereco
        }
    }