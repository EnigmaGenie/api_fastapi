
from fastapi import APIRouter,Depends
from controller.Test_Controller import TestController
from repository.article_repository import ArticleRepository
from sqlmodel import Session

from schemas.article_schema import ArticleCreate,ArticleRead
from core.database import get_session

router = APIRouter()

@router.get("/test")
def bonjour():
   return TestController.get_bonjour()

@router.get("/test/{id}")
def tt(id: int,session: Session =Depends(get_session)):
   article_repo = ArticleRepository(session= session)
   name = article_repo.get_by_id(id)
   return {"Message": name}