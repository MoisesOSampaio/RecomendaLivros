
## FAZER TESTES RECOMENDACAO
def test_marcarLivroComoGostei(client,db_session):
    id_livro = "q82uCgAAQBAJ"
    resp = client.post("/api/selectLivro/{id}", json={})
    assert resp.status_code == 201, f"Erro ao registrar recomendação: {resp.json()}"
    assert resp.json()["livro_id"] == id_livro
    id = resp.json()["id"]
    usuario = db_session.execute(select(Usuarios).where(Usuarios.id == id)).scalar_one_or_none()
    assert usuario is not None
    assert usuario.email == "moises@gmail.com"