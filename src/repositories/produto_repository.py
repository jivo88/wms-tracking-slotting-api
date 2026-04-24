from sqlalchemy.orm import Session
from src.models.produto import Produto

def criar_produto(db: Session, nome: str, tipo: str, giro: str):
    produto = Produto(nome=nome, tipo=tipo, giro=giro)
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto