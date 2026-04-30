import os
from sqlmodel import SQLModel,create_engine,Session
from dotenv import load_dotenv

load_dotenv() #chargement des variables d'environements

DB_USER = os.getenv('DB_USER','root')
DB_PASSWORD = os.getenv('DB_PASSWORD','')
DB_HOST = os.getenv('DB_HOST',"localhost")
DB_PORT = os.getenv('DB_PORT','3306')
DB_NAME = os.getenv('DB_NAME',"petit_commerce")
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL,echo=True,pool_pre_ping=True)

def create_db_and_tables():
    #importation des models
    from models.Admin import Admin
    from models.ArticleModels import Articles

    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
    