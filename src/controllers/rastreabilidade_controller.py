from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.models.movimentacao import Movimentacao

router = APIRouter(prefix="/rastreabilidade", tags=["Rastreabilidade"])

@router.get("/{lote_id}")
def historico_lote(lote_id: int, db: Session = Depends(get_db)):
    movimentacoes = db.query(Movimentacao).filter(Movimentacao.lote_id == lote_id).all()

    return [
        {
            "tipo": m.tipo,
            "endereco": m.endereco
        }
        for m in movimentacoes
    ]