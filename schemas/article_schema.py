
from pydantic import BaseModel
from datetime import datetime
from typing import Optional,List

class ArticleCreate(BaseModel):
    titre: str
    prix: int

class ArticleUpdate(BaseModel):
    titre: Optional[str] = None
    prix: Optional[int] = None

class ArticleRead(BaseModel):
    id: int
    titre: str
    prix: int
    photo: str
    createdAt: datetime
    class Config:
        from_attributes = True

class ArticlePage(BaseModel):
    items: List[ArticleRead]
    total: int
    page: int
    limit: int
    total_pages: int