from sqlalchemy.orm import Session
from src.repositories.produto_repository import criar_produto

def criar_produto_service(db: Session, nome: str, tipo: str, giro: str):
    return criar_produto(db, nome, tipo, giro)