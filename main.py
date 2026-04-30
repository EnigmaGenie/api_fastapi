from fastapi import FastAPI,Request
from router import TestRouter, AuthRouter, ArticleRouter ,ClientRouter
from middleware.lookRequete import LookRequete
from core.database import create_db_and_tables,get_session
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Mon API")

#ajout du cors
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True, allow_methods=["*"],allow_headers=["*"])
#creation des tables au demarage
@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    
#monte le dossier uploads sur /uploads
app.mount("/uploads",StaticFiles(directory="uploads"), name="uploads")

#Appele Des Middleware
app.add_middleware(LookRequete)

#Appele Router De L'API
app.include_router(TestRouter.router)
app.include_router(AuthRouter.router)
app.include_router(ArticleRouter.router)
app.include_router(ClientRouter.router)
