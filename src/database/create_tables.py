from src.database.connection import engine, Base
from src.models.produto import Produto
from src.models.endereco import Endereco
from src.models.lote import Lote
from src.models.movimentacao import Movimentacao

Base.metadata.create_all(bind=engine)