from sqlalchemy.orm import Session
from fastapi import HTTPException

from src.repositories.lote_repository import criar_lote
from src.models.produto import Produto
from src.models.lote import Lote


def criar_lote_service(db: Session, numero_lote: str, validade: str, produto_id: int):

    #  Validar se o produto existe
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    #  evitar lote duplicado
    lote_existente = db.query(Lote).filter(Lote.numero_lote == numero_lote).first()

    if lote_existente:
        raise HTTPException(status_code=400, detail="Lote já cadastrado")

    #  Criar lote
    return criar_lote(db, numero_lote, validade, produto_id)