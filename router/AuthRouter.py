
from fastapi import APIRouter,Header,Depends
from controller.Test_Controller import TestController
from controller.AuthController import AuthController
from schemas.auth_schema import LoginRequest
from sqlmodel import Session
from core.database import get_session
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from middleware.security import security_token
router = APIRouter()
security =  HTTPBearer()

#la router pour la connexion Admin
@router.post("/auth")
def login(data: LoginRequest,session: Session = Depends(get_session)):
    return  AuthController.connexion(session,data)

#la router pour la deconnexion
@router.get("/auth")
def logout(session: Session = Depends(get_session),credentials: HTTPAuthorizationCredentials  = Depends(security)):
    token = credentials.credentials
    return AuthController.deconnexion(session=session,token= token)
