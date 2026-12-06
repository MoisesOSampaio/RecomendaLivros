from src.livros.schemas import LivroSchema, ImageLivro
def test_pegar_livros(client):
    response = client.get("api/livros", params={"titulo": "duna", "key": "minha_chave_google_book_test"})
    assert response.status_code == 200, "A requisição não retornou status code 200"
    data = response.json()
    assert isinstance(data, list), "A resposta não é uma lista"
    assert len(data) > 0, "A lista de livros retornada está vazia"
    assert data[0]["titulo"] == "Duna", "O título do primeiro livro retornado não é Duna"


def test_pegar_livro(client):
    id = "q82uCgAAQBAJ"
    response = client.get(f"api/livros/{id}", params={"key": "minha_chave_google_book_test"})
    assert response.status_code == 200, "A requisição não retornou status code 200"
    data = response.json()
    assert isinstance(data, dict), "A resposta não é um dicionário"
    assert data["id"] == id, "O ID do livro retornado não é o esperado"
    assert data["titulo"] == "Duna", "O título do livro retornado não é Duna"


def test_pegar_livros_inexistente(client_erro):
    response = client_erro.get("api/livros", params={"titulo": "duna", "key": "minha_chave_google_book_test"})
    assert response.status_code == 404, "A requisição não retornou status code 404"
    assert response.json() == {'detail': 'Nenhum livro encontrado com o título fornecido.'}, "A mensagem de erro não é a esperada"


def test_pegar_livro_inexistente(client_erro):
    id = "q82uCgAAQBAJ"
    response = client_erro.get(f"api/livros/{id}", params={"key": "minha_chave_google_book_test"})
    assert response.status_code == 503, "A requisição não retornou status code 503"
    assert response.json() == {'detail': 'Service temporarily unavailable.'}, "A mensagem de erro não é a esperada"


# @router_livros.get("/livros", response_model=list[LivroSchema], status_code=200, tags=["Livros"])
# async def pegarLivros(request: Request, titulo: str, page: int = 1,http: httpx.AsyncClient = Depends(get_http) ):
#     # params = {
#     # "q": "intitle:duna",
#     # "startIndex": page,
#     # "key": os.getenv('GOOGLE_BOOKS_API_KEY'),
#     # }
#     #requests_client = request.app.requests_client
#     response = await http.get(f"https://www.googleapis.com/books/v1/volumes?q={titulo}&key={os.getenv('GOOGLE_BOOKS_API_KEY')}")
#     #response = await requests_client.get(f"https://www.googleapis.com/books/v1/volumes", params=params)
#     #print(response.json())
#     print(response.status_code)
#     data = response.json()
#     print(data)
#     if response.status_code != 200:
#         raise HTTPException(status_code=response.status_code, detail=data.get("error",{}))
#     lista_livros = []
#     #print(data)
#     print("verificando respostas")
#     print(data["totalItems"])
#     if data.get("totalItems", 0) == 0:
#         raise HTTPException(status_code=404, detail="Nenhum livro encontrado com o título fornecido.") 
#     for d in data["items"]: 
#         lista_livros.append(LivroSchema(
#             id=d["id"],
#             titulo=d["volumeInfo"].get("title"),
#             subtitulo=d["volumeInfo"].get("subtitle"),
#             autores=d["volumeInfo"].get("authors"),
#             editora=d["volumeInfo"].get("publisher"),
#             data_publicacao=d["volumeInfo"].get("publishedDate"),
#             descricao=d["volumeInfo"].get("description"),
#             paginas=d["volumeInfo"].get("pageCount"),
#             categorias=d["volumeInfo"].get("categories"),
#             notaMedia=d["volumeInfo"].get("averageRating"),
#             ratingsCount=d["volumeInfo"].get("ratingsCount"),
#             adulto=d["volumeInfo"].get("maturityRating"),
#             infoLink=d["volumeInfo"].get("infoLink"),
#             volumeLink=d["volumeInfo"].get("canonicalVolumeLink"),
#             imagem=ImageLivro(
#                 smallThumbnail=d["volumeInfo"].get("imageLinks", {}).get("smallThumbnail"),
#                 thumbnail=d["volumeInfo"].get("imageLinks", {}).get("thumbnail")
#             )
#         ))
#     print(len(lista_livros))
#     return lista_livros

