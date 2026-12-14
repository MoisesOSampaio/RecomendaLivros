from sqlalchemy import select
from src.usuarios.model import Usuarios

## CREATE USUARIO
def test_criarUsuario(client,db_session):
    resp = client.post("/api/usuarios", json={"email": "moises2@gmail.com", "nome": "moises", "senha": "senha123"})
    assert resp.status_code == 201, f"Erro ao criar usuário: {resp.json()}"
    assert resp.json()["email"] == "moises2@gmail.com"
    assert resp.json()["nome"] == "moises"
    id = resp.json()["id"]
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == id)).scalar_one_or_none()
    assert usuario is not None
    assert usuario.email == "moises2@gmail.com"

def test_criarUsuarioDuplicado(client,db_session):
    resp = client.post("/api/usuarios", json={"email": "moises@gmail.com", "nome": "moises", "senha": "senha123"})
    assert resp.status_code == 400, f"Erro usuario com mesmo email passou na verificação: {resp.json()}"
    usuarios = db_session.execute(select(Usuarios).where(Usuarios.email == "moises@gmail.com")).scalars().all()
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
    id = gerarUsuario.id
    resp = client.delete(f"/api/usuarios/{id}")
    resp = client.delete(f"/api/usuarios/{id}")
    assert resp.status_code == 404, f"Erro ao deletar usuário: {resp.json()}"
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == gerarUsuario.id)).scalar_one_or_none()
    assert usuario is None, "Usuário inexistente permanece na base"
    # assert usuario is None

def test_deletarUsuarioNaoPermitido(client, db_session,gerarUsuario):
    id = gerarUsuario.id + 1
    
    resp = client.delete(f"/api/usuarios/{id}")
    
    assert resp.status_code == 403, f"Erro ao deletar usuário: {resp.json()}"
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == gerarUsuario.id)).scalar_one_or_none()
    assert usuario is not None, "Usuário existente foi deletado incorretamente."

## test PATCH USUARIO

def test_patchUsuario(client, db_session, gerarUsuario):
    user_old = gerarUsuario
    usuariod_old = gerarUsuario.nome
    resp = client.patch(f"/api/usuarios/{user_old.id}", json={"email": "moises3@gmail.com"})
    assert resp.status_code == 200, f"Erro ao atualizar usuário: {resp.json()}"
    db_session.expire_all()  # Expira todas as instâncias para garantir que os dados sejam recarregados do banco de dados
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == user_old.id)).scalar_one()
    assert usuario.email == "moises3@gmail.com"
    assert usuario.nome == usuariod_old

def test_patchUsuarioInexistente(client,db_session,gerarUsuario):
    user_id = gerarUsuario.id
    resp = client.delete(f"/api/usuarios/{user_id}")
    resp = client.patch(f"/api/usuarios/{user_id}", json={"email": "moises42@gmail.com"})
    assert resp.status_code == 404, f"Usuario inexistente atualizado: {resp.json()}"
    db_session.expire_all()
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == user_id)).scalar_one_or_none()
    assert usuario is None, "Usuario inexistente foi atualizado incorretamente."
    #assert usuario.email != "moises42@gmail.com", "Usuario inexistente foi atualizado incorretamente."

def test_patchUsuarioNãoAutorizado(client,db_session,gerarUsuario):
    #user_id = gerarUsuario.id + 1
    user_id = gerarUsuario.id + 1
    resp = client.patch(f"/api/usuarios/{user_id}", json={"email": "moises2@gmail.com"})
    assert resp.status_code == 403, f"Usuario não autorizado, conseguiu executar endpoint patch: {resp.json()}"
## PUT USUARIO

def test_putUsuario(client, db_session, gerarUsuario):
    user_old = gerarUsuario
    resp = client.put(f"/api/usuarios/{user_old.id}", json={"email": "moises2@gmail.com", "nome": "moises2", "senha": "senhanova123"})
    assert resp.status_code == 200, f"Erro ao atualizar usuário: {resp.json()}"
    db_session.expire_all()
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == user_old.id)).scalar_one_or_none()
    assert usuario.email == "moises2@gmail.com"
    assert usuario.nome == "moises2"
    assert usuario.senha == "senhanova123"

def test_putUsuarioInexistente(client, db_session, gerarUsuario):
    user_id = 1
    resp = client.delete(f"/api/usuarios/{user_id}")
    resp = client.put(f"/api/usuarios/{user_id}", json={"email": "moises2@gmail.com", "nome": "moises2", "senha": "senhanova123"})
    assert resp.status_code == 404, f"Usuario inexistente atualizado: {resp.json()}"
    db_session.expire_all()
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == gerarUsuario.id)).scalar_one_or_none()
    assert usuario is None, "Usuario inexistente foi atualizado incorretamente."
   
def test_putUsuarioNãoAutorizado(client,db_session,gerarUsuario):
    #user_id = gerarUsuario.id + 1
    user_id = gerarUsuario.id + 1
    resp = client.put(f"/api/usuarios/{user_id}", json={"email": "moises2@gmail.com", "nome": "moises2", "senha": "senhanova123"})
    assert resp.status_code == 403, f"Usuario não autorizado, conseguiu executar endpoint put: {resp.json()}"

