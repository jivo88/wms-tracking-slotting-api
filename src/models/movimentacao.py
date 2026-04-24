from sqlalchemy import Column, Integer, String, ForeignKey
from src.database.connection import Base

class Movimentacao(Base):
    __tablename__ = "movimentacoes"

    id = Column(Integer, primary_key=True, index=True)
    lote_id = Column(Integer, ForeignKey("lotes.id"))
    tipo = Column(String, nullable=False)  # recebimento, armazenagem, separacao, expedicao
    endereco = Column(String, nullable=True)