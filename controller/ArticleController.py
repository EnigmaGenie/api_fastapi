#Importation des services
from service.ArticleService import ArticleService
from schemas.article_schema import *
from fastapi import UploadFile,Depends,status
from sqlmodel import Session
#Le Controller
class ArticleController:
    #controller pour creer un article
    @staticmethod
    def create(session: Session,data: ArticleCreate,photo: UploadFile):
        photo = ArticleService.save_image(photo)
        article = ArticleService.create(session=session,data= data,photo= photo)
        return {"message": "Article creer avec success"}

    #controller pour modifier un article
    @staticmethod
    def update(session: Session,article_id: int,data: ArticleUpdate,photo: UploadFile | None):
        ArticleService.update(session,article_id,data,photo)
        return {"message": "Article Modifier avec success"}

    #controller pour la pagination
    @staticmethod
    def get_all(session: Session,page: int,limit: int):
        return ArticleService.get_articles_paginated(session= session,page= page,limit= limit)
    #controller pour suprimmer un article
    @staticmethod
    def delete(session: Session,article_id: int):
        a = ArticleService.delete(session= session,article_id= article_id)
        if a == False: return {"message": "L'article non trouve"}
        return {"message": "Article suprimmer avec success"}