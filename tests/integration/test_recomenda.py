from sqlalchemy import select
from src.recomenda.model import Recomendacao
## FAZER TESTES RECOMENDACAO
def test_marcarLivroComoGostei(client,db_session,gerarUsuario):
    id_livro = "q82uCgAAQBAJ"
    
    resp = client.post(f"/api/gostar/livro/{id_livro}", json={})
    assert resp.status_code == 201, f"Erro ao registrar recomendação: {resp.json()}"
    assert resp.json()["livro_id"] == id_livro
    id = resp.json()["id"]
    recomendacao = db_session.execute(select(Recomendacao).where(Recomendacao.id == id)).scalar_one_or_none()
    assert recomendacao is not None
    assert recomendacao.livro_id == id_livro
    assert recomendacao.user_id == gerarUsuario.id

def test_marcarLivroComoGostei_livroJaMarcado(client,db_session,gerarUsuario, gerarRecomendacao):
    id_livro = gerarRecomendacao.livro_id
    resp = client.post(f"/api/gostar/livro/{id_livro}")
    assert resp.status_code == 400, f"Erro ao registrar recomendação: {resp.json()}"
    assert resp.json()["detail"] == "Livro já marcado como gostei"

def test_marcarLivroComoGostei_livroInvalido(client,db_session,gerarUsuario):
    id_livro = "livro_invalido"
    resp = client.post(f"/api/gostar/livro/{id_livro}")
    assert resp.status_code == 400, f"Erro ao registrar recomendação: {resp.json()}"
    assert resp.json()["detail"] == "Livro não encontrado ou inválido"

## Testes Adicionais 
# 1- Testar marcar livro como gostei com livro_id inválido
# 2 - Testar marcar livro que já foi marcado como gostei



## DELETE
def test_desmarcarLivroComoGostei(client,db_session,gerarRecomendacao):
    id_recomendacao = gerarRecomendacao.id
    resp = client.delete(f"/api/gostar/livro/{id_recomendacao}")
    assert resp.status_code == 200, f"Erro ao desmarcar livro como gostei: {resp.json()}"
    response = resp.json()
    print(response)
    assert response['livro_id'] == gerarRecomendacao.livro_id
    assert response['user_id'] == gerarRecomendacao.user_id
    assert response['id'] == gerarRecomendacao.id
    recomendacao = db_session.execute(select(Recomendacao).where(Recomendacao.id == id_recomendacao)).scalar_one_or_none()
    assert recomendacao is None

def test_desmarcarRecomendacaoQueNaoExiste(client,db_session):
    id_recomendacao = "recomendacao_inexistente"
    resp = client.delete(f"/api/gostar/livro/{id_recomendacao}")
    assert resp.status_code == 404, f"Erro ao desmarcar recomendação: {resp.json()}"

def test_desmarcarRecomendacaoQuePertenceAOutroUsuario(client,db_session,gerarUsuario, gerarRecomendacao):
    # Criar um usuário diferente
    outro_usuario = gerarUsuario()
    # Criar uma recomendação para o outro usuário
    recomendacao_outro_usuario = gerarRecomendacao(user_id=outro_usuario.id)
    resp = client.delete(f"/api/gostar/livro/{recomendacao_outro_usuario.id}")
    assert resp.status_code == 403, f"Erro ao desmarcar recomendação: {resp.json()}"

## GET

def test_obterRecomendacoes(client,db_session,gerarRecomendacao, gerarUsuario):
    resp = client.get(f"/api/livrospreferidos")
    assert resp.status_code == 200, f"Erro ao obter recomendações: {resp.json()}"
    response = resp.json()
    assert isinstance(response, list)
    assert len(response) > 0
    recomendacao = response[0]
    assert recomendacao['livro_id'] == gerarRecomendacao.livro_id
    assert recomendacao['user_id'] == gerarRecomendacao.user_id
    assert recomendacao['id'] == gerarRecomendacao.id

def test_obterRecomendacoes_usuarioSemRecomendacoes(client,db_session,gerarUsuario):
    resp = client.get(f"/api/livrospreferidos")
    assert resp.status_code == 200, f"Erro ao obter recomendações: {resp.json()}"
    assert resp.json() == [], "Esperado lista vazia para usuário sem recomendações"

# def test_obterRecomendacoes_outroUsuario(client,db_session,gerarUsuario, gerarRecomendacao):
#     outro_usuario = gerarUsuario()
    
### Testes adicionais
# 1 - Testar obter recomendações quando não houver recomendações para o usuário
# 2 - Testar obter recomendações de outro usuário