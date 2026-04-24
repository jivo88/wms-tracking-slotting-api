from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    nome: str
    tipo: str
    giro: str

class ProdutoResponse(BaseModel):
    id: int
    nome: str
    tipo: str
    giro: str

    class Config:
        from_attributes = True