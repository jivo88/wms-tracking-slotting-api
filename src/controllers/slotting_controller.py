from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.models.produto import Produto
from src.services.slotting_service import sugerir_endereco

router = APIRouter(prefix="/enderecos", tags=["Endereços"])

@router.get("/sugestao/{produto_id}")
def sugerir(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        return {"erro": "Produto não encontrado"}

    return sugerir_endereco(produto)