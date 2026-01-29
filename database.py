#responsavel pela conexao com o banco de dados
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import sessionmaker

DATABASE_URL ="postgresql://postgres:postgres@localhost/escola"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
#vai comunicar com o banco de dados

Base = declarative_base()
#vai definir as entidades do banco de dados