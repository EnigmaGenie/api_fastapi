

from fastapi import APIRouter,Depends,UploadFile,Form,File,status,Query
from controller.ClientController import *
from sqlmodel import Session
from schemas.client_schema import *
from core.database import get_session
router = APIRouter()


#route pour creer un client
@router.post("/client")
def create_client(data: ClientCreate,session: Session = Depends(get_session)):
    return ClientController.create_client(session= session,data= data)


#recuperer les clients avec la pagination 
@router.get("/client")
def get_articles(page: int = Query(1,ge=1),limit: int = Query(4,ge=1,le=10),session: Session = Depends(get_session)):
    return ClientController.get_all(session= session,page= page,limit= limit)
