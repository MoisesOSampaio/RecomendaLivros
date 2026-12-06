from sqlalchemy import select
from src.usuarios.model import Usuarios

## CREATE USUARIO
def test_criarUsuario(client,db_session):
    resp = client.post("/api/usuarios", json={"email": "moises@gmail.com", "usuario": "moises", "senha": "senha123"})
    assert resp.status_code == 201, f"Erro ao criar usuário: {resp.json()}"
    assert resp.json()["email"] == "moises@gmail.com"
    assert resp.json()["usuario"] == "moises"
    id = resp.json()["id"]
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == id)).scalar_one_or_none()
    assert usuario is not None
    assert usuario.email == "moises@gmail.com"

def test_criarUsuarioDuplicado(client,db_session,gerarUsuario):
    resp = client.post("/api/usuarios", json={"email": gerarUsuario.email, "usuario": "moises", "senha": "senha123"})
    assert resp.status_code == 400, f"Erro usuario com mesmo email passou na verificação: {resp.json()}"
    usuarios = db_session.execute(select(Usuarios).where(Usuarios.email == gerarUsuario.email)).scalars().all()
    assert len(usuarios) == 1, "Mais de um usuário com o mesmo email foi cadastrado."

## OBTER USUARIO
def test_obterUsuario(client,gerarUsuario):
    id = gerarUsuario.id
    resp = client.get(f"/api/usuarios/{id}")
    assert resp.status_code == 200, f"Erro ao obter usuário: {resp.json()}"
    assert resp.json()["email"] == "moises@gmail.com"

def test_obterUsuarioInexistente(client,gerarUsuario):
    id = gerarUsuario.id + 1
    resp = client.get(f"/api/usuarios/{id}")
    assert resp.status_code == 404, f"Usuário inexistente foi retornado: {resp.json()}"

## DELETAR USUARIO
def test_deletarUsuario(client, db_session,gerarUsuario):
    id = gerarUsuario.id
    
    resp = client.delete(f"/api/usuarios/{id}")
    
    assert resp.status_code == 200, f"Erro ao deletar usuário: {resp.json()}"
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == id)).scalar_one_or_none()
    assert usuario is None

def test_deletarUsuarioInexistente(client, db_session,gerarUsuario):
    id = gerarUsuario.id + 1
    resp = client.delete(f"/api/usuarios/{id}")
    assert resp.status_code == 404, f"Erro ao deletar usuário: {resp.json()}"
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == gerarUsuario.id)).scalar_one_or_none()
    assert usuario is not None, "Usuário existente foi deletado incorretamente."
    # assert usuario is None
## test PATCH USUARIO

def test_patchUsuario(client, db_session, gerarUsuario):
    user_old = gerarUsuario
    usuariod_old = gerarUsuario.usuario
    resp = client.patch(f"/api/usuarios/{user_old.id}", json={"email": "moises2@gmail.com"})
    assert resp.status_code == 200, f"Erro ao atualizar usuário: {resp.json()}"
    db_session.expire_all()  # Expira todas as instâncias para garantir que os dados sejam recarregados do banco de dados
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == user_old.id)).scalar_one()
    assert usuario.email == "moises2@gmail.com"
    assert usuario.usuario == usuariod_old

def test_patchUsuarioInexistente(client,db_session,gerarUsuario):
    user_id = gerarUsuario.id + 1
    resp = client.patch(f"/api/usuarios/{user_id}", json={"email": "moises2@gmail.com"})
    assert resp.status_code == 404, f"Usuario inexistente atualizado: {resp.json()}"
    db_session.expire_all()
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == gerarUsuario.id)).scalar_one()
    assert usuario.usuario != "moises2", "Usuario inexistente foi atualizado incorretamente."
## PUT USUARIO

def test_putUsuario(client, db_session, gerarUsuario):
    user_old = gerarUsuario
    resp = client.put(f"/api/usuarios/{user_old.id}", json={"email": "moises2@gmail.com", "usuario": "moises2", "senha": "senhanova123"})
    assert resp.status_code == 200, f"Erro ao atualizar usuário: {resp.json()}"
    db_session.expire_all()
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == user_old.id)).scalar_one()
    assert usuario.email == "moises2@gmail.com"
    assert usuario.usuario == "moises2"
    assert usuario.senha == "senhanova123"

def test_putUsuarioInexistente(client, db_session, gerarUsuario):
    user_id = gerarUsuario.id + 1
    resp = client.put(f"/api/usuarios/{user_id}", json={"email": "moises2@gmail.com", "usuario": "moises2", "senha": "senhanova123"})
    assert resp.status_code == 404, f"Usuario inexistente atualizado: {resp.json()}"
    db_session.expire_all()
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == gerarUsuario.id)).scalar_one()
    assert usuario.usuario != "moises2", "Usuario inexistente foi atualizado incorretamente."
   


