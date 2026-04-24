from sqlalchemy.orm import Session
from src.models.movimentacao import Movimentacao

def criar_movimentacao(db: Session, lote_id: int, tipo: str, endereco: str = None):
    movimentacao = Movimentacao(
        lote_id=lote_id,
        tipo=tipo,
        endereco=endereco
    )
    db.add(movimentacao)
    db.commit()
    db.refresh(movimentacao)
    return movimentacao