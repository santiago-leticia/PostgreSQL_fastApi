#definir as rotas dos end points da api

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from  typing import List

import models
import schemas
from database import SessionLocal, engine

#cria tabelas no postgresql
models.Base.metadata.create_all(bind=engine)


app = FastAPI()
#isso faz a conexao com o banco de dados
def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()

#fazer as rotas da aplicacao 

#rotas dos estudantes
#isso aqui cria um estudante e vai ser uma rota
#essa funcao cria um estudante no banco de dados
@app.post(
    "/estudantes/", response_model=schemas.EstudanteResponse)
def create_student(student: schemas.EstudanteCreate, db: Session= Depends(get_db)):
    #acoes do banco de dados para salvar em uma variavel
    db_student = models.Estudante(
        **student.model_dump()#isso sao dicionarios , vao confeter
        #para criar um objetos estudantes
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

#enviar o metrico da requisicao
#quando faz uma requisicao get para essa rota, ele retorna a lista de estudantes
#vai mostrar todos os estudantes cadastrados no banco de dados
@app.get('/estudantes/', response_model=List[schemas.EstudanteResponse])
def read_students(db: Session = Depends(get_db())):
    students= db.query(models.Estudante).all()
    return students