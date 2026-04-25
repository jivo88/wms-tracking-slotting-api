from sqlalchemy.orm import Session
from fastapi import HTTPException

from src.repositories.lote_repository import criar_lote
from src.models.produto import Produto
from src.models.lote import Lote


def criar_lote_service(db: Session, numero_lote: str, validade: str, produto_id: int):

    produto = db.query(Produto).filter(Produto.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    lote_existente = db.query(Lote).filter(Lote.numero_lote == numero_lote).first()
    if lote_existente:
        raise HTTPException(status_code=400, detail="Lote já cadastrado")

    lote = criar_lote(db, numero_lote, validade, produto_id)

    return {
        "status": "sucesso",
        "dados": {
            "id": lote.id,
            "numero_lote": lote.numero_lote
        }
    }