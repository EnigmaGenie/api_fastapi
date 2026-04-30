from sqlmodel import Session,select
from repository.article_repository import ArticleRepository
from fastapi import HTTPException,UploadFile,File,Depends
from schemas.article_schema import ArticleCreate,ArticleRead
from pathlib import Path
from models.ArticleModels import Articles
import shutil, uuid
from utils.utils_photo import delete_article_photo , save_article_photo
from math import ceil
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class ArticleService:
    #service pour enregistre l'image
    @staticmethod
    def save_image(photo: UploadFile):
        if not photo.content_type.startswith("image/"):
            raise HTTPException(400,"Fichier doit etre une image")
        ext = photo.filename.split(".")[-1]
        random_id = uuid.uuid4()
        filename = f"{random_id}.{ext}"
        file_path = UPLOAD_DIR / filename

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(photo.file,buffer)

        return f"/upload/{filename}"
    #service pour creer un article
    @staticmethod
    def create(session: Session,data: ArticleCreate,photo: str):
        article = Articles(titre= data.titre,prix= data.prix,photo= photo)
        article_repo = ArticleRepository(session= session)
        article_repo.create(article= article)
        

    #service pour lire un article
    @staticmethod
    def get_by_id():
        pass

    #service pour modifier un article
    @staticmethod
    def update(session: Session,article_id: int,data: ArticleUpdate,photo: UploadFile | None):
        article_repo = ArticleRepository(session= session)
        article = article_repo.get_by_id(article_id= article_id)
        
        #Modiffier les champs texte si fournie
        update_data = data.model_dump(exclude_unset = True)
        for key,value in update_data.items():
            setattr(article,key,value)

        #Update photo si fournie
        if photo:
            delete_article_photo(article.photo)
            article.photo = save_article_photo(photo)

        return article_repo.update(article= article)
    #service pour recuperer les articles avec pagination
    @staticmethod
    def get_articles_paginated(session: Session,page: int,limit: int):
        offset = (page - 1) *limit
        article_repo = ArticleRepository(session= session)
        items, total = article_repo.get_all_paginated(offset= offset,limit= limit)
        total_pages = ceil(total / limit)

        return { "items": items,"total": total,"page": page,"limit": limit,"total_pages": total_pages }
    #service pour suprimmer un article
    @staticmethod
    def delete(session: Session,article_id: int):
        article_repo = ArticleRepository(session= session)
        article = article_repo.get_by_id(article_id= article_id)
        if not article:
            return False
        #suppression de la photo
        delete_article_photo(article.photo)

        article_repo.delete(article)
        