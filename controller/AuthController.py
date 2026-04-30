#importation du service
from service.AuthService import AuthService 
from schemas.auth_schema import LoginRequest, TokenResponse
from sqlmodel import Session
from fastapi import HTTPException

class AuthController:
    #se connecter en tant que admin
    @staticmethod
    def connexion(session: Session,data: LoginRequest):
        try:
            tok =  AuthService.Conn(session,data.email, data.mtp)
            token = TokenResponse(access_token = tok)
            return {"success": "Bravo Vous etez Connecter", "token": token}
        except ValueError as e:
            raise HTTPException(status_code=401, detail=str(e))

    #se deconnecter en tant que admin
    @staticmethod
    def deconnexion(session: Session,token: str):
        AuthService.DeConn(session= session,token= token)
        return {"msg": "Vous etez deconnecter"}