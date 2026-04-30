
from sqlmodel import Session,select,func
from models.ClientModels import Client

class ClientRepository:
    def __init__(self,session: Session):
        self.session = session
   
    def create(self, client: Client):
        self.session.add(client)
        self.session.commit()
        self.session.refresh(client)
       
        

   
    def get_clients(self,offset: int,limit: int):
        total_statement = select(func.count(Client.id))
        total = self.session.exec(statement= total_statement).one()

        statement = select(Client).offset(offset= offset).limit(limit= limit).order_by(Client.id.desc())
        items = self.session.exec(statement).all()

        return items, total