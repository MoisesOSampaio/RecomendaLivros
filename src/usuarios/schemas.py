from pydantic import BaseModel, ConfigDict, EmailStr
from pydantic.fields import Field

class TokenDTO(BaseModel):
    access_token: str
    token_type: str

class UsuarioDTO(BaseModel):
    email: EmailStr
    usuario: str
    senha: str = Field(min_length=8)

class UsuarioDTOPatch(BaseModel):
    email: str | None = None
    usuario: str | None = None
    senha: str | None = Field(default=None,min_length=8)

class UsuarioResponseDTO(UsuarioDTO):
    id: int
    model_config = ConfigDict(from_attributes=True)