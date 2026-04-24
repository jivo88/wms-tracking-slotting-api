from src.database.connection import engine, Base
from src.models.produto import Produto
from src.models.endereco import Endereco

Base.metadata.create_all(bind=engine)