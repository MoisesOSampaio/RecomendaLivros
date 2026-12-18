from pydantic import BaseModel, ConfigDict
class Recomendação(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int
    user_id : int
    livro_id : str