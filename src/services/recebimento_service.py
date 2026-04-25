from sqlalchemy.orm import Session
from fastapi import HTTPException

from src.repositories.lote_repository import criar_lote
from src.repositories.movimentacao_repository import criar_movimentacao
from src.models.produto import Produto
from src.models.lote import Lote
from src.services.slotting_service import sugerir_endereco


def receber_produto(db: Session, produto_id: int, numero_lote: str, validade: str):

    produto = db.query(Produto).filter(Produto.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    lote_existente = db.query(Lote).filter(Lote.numero_lote == numero_lote).first()
    if lote_existente:
        raise HTTPException(status_code=400, detail="Lote já cadastrado")

    lote = criar_lote(db, numero_lote, validade, produto_id)

    criar_movimentacao(db, lote.id, "recebimento")

    sugestao = sugerir_endereco(produto)

    return {
        "status": "sucesso",
        "dados": {
            "mensagem": "Recebimento realizado com sucesso",
            "lote_id": lote.id,
            "sugestao_endereco": sugestao
        }
    }