from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from sqlalchemy import select
from src.usuarios.database import get_db
from src.usuarios.model import Usuarios
from src.usuarios.auth import get_current_user
from src.recomenda.model import Recomendacao
from src.recomenda.schemas import Recomendação
from typing import Annotated
router_recomendacao = APIRouter()
    
@router_recomendacao.post("/gostar/livro/{livro_id}", status_code=201, tags=["Recomendações"], response_model=Recomendação)
def marcarComoGostei(livro_id:str, db : Annotated[Session, Depends(get_db)],currentUser : Annotated[Usuarios, Depends(get_current_user)]):


    recomendacao_existente = db.execute(select(Recomendacao).where(Recomendacao.user_id == currentUser.id, Recomendacao.livro_id == livro_id)).scalar_one_or_none()
    print(recomendacao_existente)
    if recomendacao_existente:
        raise HTTPException(status_code=400, detail="Livro já marcado como gostei")
    recomendacao = Recomendacao(user_id=currentUser.id, livro_id=livro_id)
    db.add(recomendacao)
    db.commit()
    db.refresh(recomendacao)
    return recomendacao

@router_recomendacao.delete("/gostar/livro/{id_recomendacao}", status_code=200, tags=["Recomendações"], response_model=Recomendação)
def desmarcarComoGostei(id_recomendacao: int, db : Annotated[Session, Depends(get_db)],currentUser : Annotated[Usuarios, Depends(get_current_user)]):
    recomendacao = db.execute(select(Recomendacao).where(Recomendacao.id == id_recomendacao)).scalar_one_or_none()

    if not recomendacao:
        raise HTTPException(status_code=404, detail="Recomendação não encontrada")
    db.delete(recomendacao)
    db.commit()
    return recomendacao

@router_recomendacao.get("/livrospreferidos", status_code=200, tags=["Recomendações"], response_model=list[Recomendação])
def obterRecomendacoes(db : Annotated[Session, Depends(get_db)],currentUser : Annotated[Usuarios, Depends(get_current_user)]):
    recomendacoes = db.execute(select(Recomendacao).where(Recomendacao.user_id == currentUser.id)).scalars().all()
    if recomendacoes is None:
        raise HTTPException(status_code=404, detail="Nenhuma recomendação encontrada")
    return recomendacoes