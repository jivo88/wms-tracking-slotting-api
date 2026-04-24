from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.database.connection import Base

class Lote(Base):
    __tablename__ = "lotes"

    id = Column(Integer, primary_key=True, index=True)
    numero_lote = Column(String, nullable=False)
    validade = Column(String, nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"))

    produto = relationship("Produto")