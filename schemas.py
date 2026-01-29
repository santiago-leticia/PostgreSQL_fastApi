#Parte da valiacao dos dados de entrada e saida da api
from pydantic import BaseModel

class EstudanteBase(BaseModel):
    nome: str
    idade: int

class EstudanteCreate(EstudanteBase):
    pass
    #porque ja tem tudo que precisa de EstudanteBase

class EstudanteResponse(EstudanteBase):
    id: int
    class Config:
        from_attributes = True


class MatriculaBase(BaseModel):
    estudante_id: int
    nome_disciplina: str

class MatriculaCreate(MatriculaBase):
    pass

class MatriculaResponse(MatriculaBase):
    id: int 
    class Config:
        from_attributes = True