from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.schemas.recebimento_schema import RecebimentoCreate
from src.services.recebimento_service import receber_produto

router = APIRouter(prefix="/recebimentos", tags=["Recebimentos"])

@router.post("/")
def receber(recebimento: RecebimentoCreate, db: Session = Depends(get_db)):
    return receber_produto(
        db,
        recebimento.produto_id,
        recebimento.numero_lote,
        recebimento.validade
    )