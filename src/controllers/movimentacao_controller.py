from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.deps import get_db
from src.schemas.movimentacao_schema import MovimentacaoCreate
from src.services.movimentacao_service import movimentar_lote

router = APIRouter(prefix="/movimentacoes", tags=["Movimentações"])

@router.post("/")
def movimentar(mov: MovimentacaoCreate, db: Session = Depends(get_db)):
    return movimentar_lote(db, mov.lote_id, mov.tipo, mov.endereco)