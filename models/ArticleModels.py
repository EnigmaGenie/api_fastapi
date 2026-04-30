from sqlmodel import SQLModel,Field
from typing import Optional
from datetime import datetime

class Articles(SQLModel, table=True):
    __tablename__ = "articles"

    id: Optional[int] = Field(default=None, primary_key=True)
    titre: str = Field(index=True, max_length=200)
    photo: str 
    prix: int 
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    deleted_at: Optional[datetime] = Field(default=None)

#schema creation
class ArticleCreate(SQLModel):
    titre: str
    photo: str
    prix: int

#schema update
class ArticleUpdate(SQLModel):
    titre: Optional[str] = None
    photo: Optional[str] = None
    id: Optional[int] = None

#schema reponse
class ArticleReponse(SQLModel):
    id: int
    titre: str
    photo: str
    prix: int
    createdAt: datetime

#schema delete

class ArticleDelete(SQLModel):
    id: int
    deleted_at: datetime
