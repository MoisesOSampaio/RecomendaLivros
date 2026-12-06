from fastapi import APIRouter, Depends, HTTPException, Request, Query
import httpx
from src.livros.schemas import BuscarLivro, LivroSchema, ImageLivro
from dotenv import load_dotenv
import os
from typing import Annotated
from src.utils.utils import get_http
from fastapi import status
router_livros = APIRouter()
load_dotenv()

@router_livros.get("/livros", response_model=list[LivroSchema], status_code=200, tags=["Livros"])
async def pegarLivros(request: Request, titulo: str, page: int = 1,http: httpx.AsyncClient = Depends(get_http) ):
    # params = {
    # "q": "intitle:duna",
    # "startIndex": page,
    # "key": os.getenv('GOOGLE_BOOKS_API_KEY'),
    # }

    response = await http.get(f"https://www.googleapis.com/books/v1/volumes?q={titulo}&key={os.getenv('GOOGLE_BOOKS_API_KEY')}")
    #print(response.status_code)
    data = response.json()
    print(data)
    #data.get("totalItems", 0) == 0:
    if response.status_code == 404:
            raise HTTPException(status_code=404, detail="Nenhum livro encontrado com o título fornecido.") 
    if response.status_code != 200:
        raise HTTPException(status_code=data['error']['code'], detail=data['error']['message'])
    lista_livros = []
    
    for d in data["items"]: 
        lista_livros.append(LivroSchema(
            id=d["id"],
            titulo=d["volumeInfo"].get("title"),
            subtitulo=d["volumeInfo"].get("subtitle"),
            autores=d["volumeInfo"].get("authors"),
            editora=d["volumeInfo"].get("publisher"),
            data_publicacao=d["volumeInfo"].get("publishedDate"),
            descricao=d["volumeInfo"].get("description"),
            paginas=d["volumeInfo"].get("pageCount"),
            categorias=d["volumeInfo"].get("categories"),
            notaMedia=d["volumeInfo"].get("averageRating"),
            ratingsCount=d["volumeInfo"].get("ratingsCount"),
            adulto=d["volumeInfo"].get("maturityRating"),
            infoLink=d["volumeInfo"].get("infoLink"),
            volumeLink=d["volumeInfo"].get("canonicalVolumeLink"),
            imagem=ImageLivro(
                smallThumbnail=d["volumeInfo"].get("imageLinks", {}).get("smallThumbnail"),
                thumbnail=d["volumeInfo"].get("imageLinks", {}).get("thumbnail")
            )
        ))
    print(len(lista_livros))
    return lista_livros

@router_livros.get("/livros/{livro_id}", response_model=LivroSchema, status_code=200, tags=["Livros"])
async def pegarLivro(livro_id: str,request: Request, http: httpx.AsyncClient = Depends(get_http)):
    response = await http.get(f"https://www.googleapis.com/books/v1/volumes/{livro_id}?key={os.getenv('GOOGLE_BOOKS_API_KEY')}")
    d = response.json()
    print(response.status_code)
    print(d)
    if response.status_code != 200:
        raise HTTPException(status_code=d['error']['code'], detail=d['error']['message'])
    
    livro = LivroSchema(
            id=d["id"],
            titulo=d["volumeInfo"].get("title"),
            subtitulo=d["volumeInfo"].get("subtitle"),
            autores=d["volumeInfo"].get("authors"),
            editora=d["volumeInfo"].get("publisher"),
            data_publicacao=d["volumeInfo"].get("publishedDate"),
            descricao=d["volumeInfo"].get("description"),
            paginas=d["volumeInfo"].get("pageCount"),
            categorias=d["volumeInfo"].get("categories"),
            notaMedia=d["volumeInfo"].get("averageRating"),
            ratingsCount=d["volumeInfo"].get("ratingsCount"),
            adulto=d["volumeInfo"].get("maturityRating"),
            infoLink=d["volumeInfo"].get("infoLink"),
            volumeLink=d["volumeInfo"].get("canonicalVolumeLink"),
            imagem=ImageLivro(
                smallThumbnail=d["volumeInfo"].get("imageLinks", {}).get("smallThumbnail"),
                thumbnail=d["volumeInfo"].get("imageLinks", {}).get("thumbnail")
            )
        )
    return livro