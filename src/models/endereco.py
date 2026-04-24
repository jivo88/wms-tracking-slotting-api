from sqlalchemy import Column, Integer, String
from src.database.connection import Base

class Endereco(Base):
    __tablename__ = "enderecos"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String, nullable=False)  # A1-01
    tipo = Column(String, nullable=False)    # normal, refrigerado, controlado