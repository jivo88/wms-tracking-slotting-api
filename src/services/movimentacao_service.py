from sqlalchemy.orm import Session
from src.repositories.movimentacao_repository import criar_movimentacao
from src.models.lote import Lote

def movimentar_lote(db: Session, lote_id: int, tipo: str, endereco: str = None):

    lote = db.query(Lote).filter(Lote.id == lote_id).first()

    if not lote:
        return {"erro": "Lote não encontrado"}

    return criar_movimentacao(db, lote_id, tipo, endereco)