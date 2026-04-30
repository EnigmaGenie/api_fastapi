from sqlmodel import SQLModel,Field,Column,JSON
from typing import Optional,List,Dict,Any
from datetime import datetime
class Client(SQLModel, table=True):
    __tablename__ = "clients"
    id: Optional[int] = Field(default=None, primary_key= True)
    email: str
    numero: int = Field(max_length= 10)
    region: str = Field(max_length=100)
    adresse: str = Field(max_length=100)
    lieu_livraison: str = Field(max_length=100)
    items: List[Dict] = Field(default=[], sa_column=Column(JSON))
    createdAt: datetime = Field(default_factory=datetime.utcnow)
