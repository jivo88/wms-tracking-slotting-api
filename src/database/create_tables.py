from src.database.connection import engine, Base
from src.models.produto import Produto

Base.metadata.create_all(bind=engine)