from sqlalchemy import Column, Integer, String
from src.database.connection import Base

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    tipo = Column(String, nullable=False)  # normal, termolabil, controlado
    giro = Column(String, nullable=False)  # alto, medio, baixo