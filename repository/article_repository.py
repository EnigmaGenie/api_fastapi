
from sqlmodel import Session, select, func
from models.ArticleModels import Articles


class ArticleRepository:

    def __init__(self, session: Session):
        self.session = session

    #recuperer un article par son id
    def  get_by_id(self, article_id: int) :
        statement = select(Articles).where(Articles.id == article_id)
        return self.session.exec(statement).first()

    #creer un article
    def create(self, article: Articles):
        self.session.add(article)
        self.session.commit()
        self.session.refresh(article)
        return article

    #creer un article
    def update(self, article: Articles):
        self.session.add(article)
        self.session.commit()
        self.session.refresh(article)
        return article
    #recuperer les articles avec la pagination
    def get_all_paginated(self,offset: int,limit: int):
        total_statement = select(func.count(Articles.id))
        total = self.session.exec(statement= total_statement).one()

        statement = select(Articles).offset(offset= offset).limit(limit= limit).order_by(Articles.id.desc())
        items = self.session.exec(statement).all()

        return items, total
    #suprimmer un article
    def delete(self, article: Articles):
        self.session.delete(article)
        self.session.commit()
        
       
        
        