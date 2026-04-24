from sqlalchemy.orm import Session
from src.repositories.lote_repository import criar_lote

def criar_lote_service(db: Session, numero_lote, validade, produto_id):
    return criar_lote(db, numero_lote, validade, produto_id)