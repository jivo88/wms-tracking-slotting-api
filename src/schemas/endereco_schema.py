from pydantic import BaseModel

class EnderecoResponse(BaseModel):
    id: int
    codigo: str
    tipo: str

    class Config:
        from_attributes = True