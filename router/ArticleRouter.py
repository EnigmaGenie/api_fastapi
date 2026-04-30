
from fastapi import APIRouter,Depends,UploadFile,Form,File,status,Query
from controller.ArticleController import ArticleController
from middleware.security import security_token
from sqlmodel import Session
from schemas.article_schema import ArticleCreate , ArticleUpdate
from core.database import get_session
router = APIRouter(dependencies=[Depends(security_token)])

#recuperer l'article avec la pagination 
@router.get("/article")
def get_articles(page: int = Query(1,ge=1),limit: int = Query(4,ge=1,le=10),session: Session = Depends(get_session)):
    return ArticleController.get_all(session= session,page= page,limit= limit)

#route pour recuperer un article par son id
@router.get("/article/{id}")
def By_article():
    pass

#route pour creer un article
@router.post("/article")
def create_article(titre: str = Form(...),prix: int = Form(...),photo: UploadFile =File(...),session: Session = Depends(get_session)):
    data = ArticleCreate(titre= titre, prix= prix)
    return ArticleController.create(session= session,data= data, photo= photo)

#route pour modifier un article 
@router.patch("/article/{article_id}")
def update_article(article_id: int,titre: str = Form(None),prix: int = Form(None),photo: UploadFile | None = File(None),session: Session = Depends(get_session)):
    data = ArticleUpdate(titre = titre, prix = prix)
    return ArticleController.update(session,article_id,data,photo)

#route pour suprimmer un article
@router.delete("/article/{article_id}")
def delete_article(article_id: int, session: Session = Depends(get_session)):
    return ArticleController.delete(session= session,article_id= article_id)
