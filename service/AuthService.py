from sqlmodel import Session
from repository.auth_repository import  AuthRepository
from utils import Token

class AuthService:
    
    #le service pour se connecter
    @staticmethod
    def Conn(session: Session,email: str,mtp: str):
        user_repo = AuthRepository(session)
        user = user_repo.get_by_email(email)
        if not user :
            raise ValueError("ACCESS REFUSE")
        #creation du token 
        token = Token.create_jwt(user_id= user.id)
        u = user_repo.verify_login(user)
        if  u == False:
            raise ValueError("Vous etez deja connecter")
        user_repo.update_loggin_status(user, True)

        return token
        

    #le service pour se deconnecter
    @staticmethod
    def DeConn(session: Session,token: str):
        user_id = Token.decode_jwt(token)
        user_repo = AuthRepository(session)
        user = user_repo.get_by_id(user_id["sub"])
        user_repo.update_loggin_status(user= user,status= False)