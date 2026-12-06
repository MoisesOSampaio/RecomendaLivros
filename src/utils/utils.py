import httpx
from fastapi import FastAPI, Request
def get_http(request: Request) -> httpx.AsyncClient:
    return request.app.state.http