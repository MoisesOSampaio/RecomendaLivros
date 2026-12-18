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