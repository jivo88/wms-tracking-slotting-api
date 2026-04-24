from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.schemas.lote_schema import LoteCreate
from src.services.lote_service import criar_lote_service

router = APIRouter(prefix="/lotes", tags=["Lotes"])

@router.post("/")
def criar_lote(lote: LoteCreate, db: Session = Depends(get_db)):
    return criar_lote_service(db, lote.numero_lote, lote.validade, lote.produto_id)