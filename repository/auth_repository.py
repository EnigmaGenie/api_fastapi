from sqlmodel import Session, select
from models.Admin import Admin

class AuthRepository:

    def __init__(self,session: Session):
        self.session = session

    #recherche l'admin
    def get_by_email(self,email: str):
        statement = select(Admin).where(Admin.email == email)
        return self.session.exec(statement).first()
    #recherche par l'id
    def get_by_id(self,id: int):
        statement = select(Admin).where(Admin.id == id)
        return self.session.exec(statement).first()
    #verification de la connexion de l'Admin
    def verify_login(self, user: Admin):
        u =  user.is_logged_in == True
        if  u:
            return False
        
    #Modifier la connexion de l'Admin
    def update_loggin_status(self, user: Admin,status: bool):
        user.is_logged_in = status
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)

    