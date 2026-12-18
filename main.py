import httpx
from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from src.livros.routes import router_livros
from src.usuarios.routes import router_usuarios
from src.recomenda.routes import router_recomendacao
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.http = httpx.AsyncClient(timeout=5)
    #app.requests_client = httpx.AsyncClient()
    yield
    await app.state.http.aclose()




app = FastAPI(lifespan=lifespan)
app.include_router(router_livros, prefix="/api")
app.include_router(router_usuarios, prefix="/api")
app.include_router(router_recomendacao, prefix="/api")