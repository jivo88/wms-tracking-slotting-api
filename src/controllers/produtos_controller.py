from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.services.produto_service import criar_produto_service

router = APIRouter(prefix="/produtos", tags=["Produtos"])

@router.post("/")
def criar_produto(nome: str, tipo: str, giro: str, db: Session = Depends(get_db)):
    return criar_produto_service(db, nome, tipo, giro)