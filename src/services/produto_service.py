from sqlalchemy.orm import Session
from fastapi import HTTPException

from src.repositories.produto_repository import criar_produto
from src.models.produto import Produto


TIPOS_VALIDOS = ["normal", "termolabil", "controlado"]
GIROS_VALIDOS = ["alto", "medio", "baixo"]


def criar_produto_service(db: Session, nome: str, tipo: str, giro: str):

    if tipo not in TIPOS_VALIDOS:
        raise HTTPException(status_code=400, detail="Tipo de produto inválido")

    if giro not in GIROS_VALIDOS:
        raise HTTPException(status_code=400, detail="Giro inválido")

    produto_existente = db.query(Produto).filter(Produto.nome == nome).first()
    if produto_existente:
        raise HTTPException(status_code=400, detail="Produto já cadastrado")

    produto = criar_produto(db, nome, tipo, giro)

    return {
        "status": "sucesso",
        "dados": {
            "id": produto.id,
            "nome": produto.nome
        }
    }