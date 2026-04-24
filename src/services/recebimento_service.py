from sqlalchemy.orm import Session
from src.repositories.lote_repository import criar_lote
from src.repositories.movimentacao_repository import criar_movimentacao
from src.models.produto import Produto
from src.services.slotting_service import sugerir_endereco

def receber_produto(db: Session, produto_id: int, numero_lote: str, validade: str):
    
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        return {"erro": "Produto não encontrado"}

    # 1. Criar lote
    lote = criar_lote(db, numero_lote, validade, produto_id)

    # 2. Gerar movimentação de recebimento
    criar_movimentacao(db, lote.id, "recebimento")

    # 3. Sugerir endereço (slotting)
    sugestao = sugerir_endereco(produto)

    return {
        "msg": "Recebimento realizado com sucesso",
        "lote_id": lote.id,
        "sugestao_endereco": sugestao
    }