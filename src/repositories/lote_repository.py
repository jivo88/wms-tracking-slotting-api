from sqlalchemy.orm import Session
from src.models.lote import Lote

def criar_lote(db: Session, numero_lote, validade, produto_id):
    lote = Lote(
        numero_lote=numero_lote,
        validade=validade,
        produto_id=produto_id
    )
    db.add(lote)
    db.commit()
    db.refresh(lote)
    return lote