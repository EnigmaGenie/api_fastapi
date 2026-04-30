from sqlmodel  import SQLModel,Field
from datetime import datetime
from typing import Optional
class Admin(SQLModel, table=True):
    __tablename__ = "admin"
    
    id: int = Field( primary_key=True)
    email: str = Field(unique=True,max_length=100)
    mtp: str = Field(max_length=20)
    is_logged_in: bool = Field(default= False)


#schema de reponse

class Adminreponse(SQLModel):
    nom: str
    mtp: str
