from fastapi import APIRouter, Depends, HTTPException, Request, Query, status   
from fastapi.security import OAuth2PasswordRequestForm
from src.usuarios.schemas import UsuarioDTO, UsuarioResponseDTO, UsuarioDTOPatch, TokenDTO
from dotenv import load_dotenv
from src.usuarios.database import get_db
from src.usuarios.model import Usuarios
from sqlalchemy import func, select
from sqlalchemy.orm import Session
import os
from typing import Annotated
from src.usuarios.auth import verify_password, create_access_token, EXPIRE_TIME, hash_password, get_current_user
from datetime import timedelta
router_usuarios = APIRouter()

@router_usuarios.post("/token", response_model=TokenDTO, status_code=200, tags=["Usuarios"])
def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[Session, Depends(get_db)]):
    usuario = db.execute(select(Usuarios).where(func.lower(Usuarios.email) == form_data.username.lower())).scalar_one_or_none()
    if not usuario or not verify_password(form_data.password, usuario.senha):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuário ou senha incorretos.")
    access_token_expires = timedelta(minutes=EXPIRE_TIME)
    access_token = create_access_token(
        data={"sub": str(usuario.id)}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router_usuarios.post("/usuarios", response_model=UsuarioResponseDTO, status_code=201, tags=["Usuarios"])
def criarUsuario(user: UsuarioDTO, db : Annotated[Session, Depends(get_db)]):
    usuario_existente = db.execute(select(Usuarios).where(func.lower(Usuarios.email) == user.email.lower())).scalar_one_or_none()
    print(usuario_existente)
    if usuario_existente is not None:
        raise HTTPException(status_code=400, detail="Usuário já existe.")
    novo_usuario = Usuarios(nome=user.nome, email=user.email, senha=hash_password(user.senha))
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario

@router_usuarios.get("/usuarios/{usuario_id}", response_model=UsuarioResponseDTO, status_code=200, tags=["Usuarios"])
def obterUsuario(usuario_id : int, db : Annotated[Session, Depends(get_db)],currentUser : Annotated[Usuarios, Depends(get_current_user)]):
    usuario = db.execute(select(Usuarios).where(Usuarios.id == usuario_id)).scalar_one_or_none()

    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    return usuario

@router_usuarios.delete("/usuarios/{usuario_id}", response_model=UsuarioResponseDTO, status_code=200, tags=["Usuarios"])
def deletarUsuario(usuario_id : int, db : Annotated[Session, Depends(get_db)], currentUser : Annotated[Usuarios, Depends(get_current_user)]):
    if currentUser.id != usuario_id:
        raise HTTPException(status_code=403, detail=f"Você não tem permissão para deletar este usuário.{usuario_id} != {currentUser.id}")
    usuario = db.execute(select(Usuarios).where(Usuarios.id == usuario_id)).scalar_one_or_none()

    if usuario is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado.")
    db.delete(usuario)
    db.commit()
    return usuario

@router_usuarios.put("/usuarios/{usuario_id}", response_model=UsuarioResponseDTO, status_code=200, tags=["Usuarios"])
def putUsuario(usuario_id : int,user : UsuarioDTO, db : Annotated[Session, Depends(get_db)], currentUser : Annotated[Usuarios, Depends(get_current_user)]):
    if currentUser.id != usuario_id:
        raise HTTPException(status_code=403, detail="Você não tem permissão para atualizar este usuário.")
    usuario = db.execute(select(Usuarios).where(Usuarios.id == usuario_id)).scalar_one_or_none()

    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    usuario.nome = user.nome
    usuario.email = user.email
    usuario.senha = user.senha
    db.commit()
    db.refresh(usuario)
    return usuario

@router_usuarios.patch("/usuarios/{usuario_id}", response_model=UsuarioResponseDTO, status_code=200, tags=["Usuarios"])
def patchUsuario(usuario_id : int,user : UsuarioDTOPatch, db : Annotated[Session, Depends(get_db)],currentUser : Annotated[Usuarios, Depends(get_current_user)]):
    if currentUser.id != usuario_id:
        raise HTTPException(status_code=403, detail="Você não tem permissão para atualizar este usuário.")
    usuario = db.execute(select(Usuarios).where(Usuarios.id == usuario_id)).scalar_one_or_none()

    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    print(user.model_dump(exclude_unset=True).items())
    for field, value in user.model_dump(exclude_unset=True).items():
        print(f"field: {field}, value: {value}")
        setattr(usuario, field, value)
    db.commit()
    db.refresh(usuario)
    return usuario

# @router_usuarios.get("/usuarios/{usuario_id}", response_model=UsuarioResponseDTO, status_code=201, tags=["Usuarios"])
# def obterUsuario(usuario_id : int, user: UsuarioDTO, db : Annotated[Session, Depends(get_db)]):
#     usuario = db.execute(select(Usuarios).where(Usuarios.id == usuario_id)).scalar_one_or_none()
#     if usuario is None:
#         raise HTTPException(status_code=404, detail="Usuário não encontrado.")
#     return usuario