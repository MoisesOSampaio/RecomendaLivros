from pydantic import BaseModel
from datetime import date 

class ImageLivro(BaseModel):
    smallThumbnail : str | None
    thumbnail : str | None

class BuscarLivro(BaseModel):
    titulo: str

class LivroSchema(BaseModel):
    id : str
    titulo : str
    subtitulo : str | None
    autores : list[str] | None
    editora : str | None
    data_publicacao : str | None
    descricao : str | None
    paginas : int | None
    categorias : list[str] | None
    notaMedia : float | None
    ratingsCount : int | None
    adulto : str | None
    infoLink : str | None
    volumeLink : str | None
    imagem : ImageLivro | None

