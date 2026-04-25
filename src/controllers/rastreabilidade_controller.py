from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.models.movimentacao import Movimentacao

router = APIRouter(prefix="/rastreabilidade", tags=["Rastreabilidade"])


@router.get("/{lote_id}")
def rastrear_lote(lote_id: int, db: Session = Depends(get_db)):

    movimentacoes = db.query(Movimentacao)\
        .filter(Movimentacao.lote_id == lote_id)\
        .all()

    if not movimentacoes:
        raise HTTPException(status_code=404, detail="Nenhuma movimentação encontrada para este lote")

    return [
        {
            "tipo": m.tipo,
            "endereco": m.endereco
        }
        for m in movimentacoes
    ]