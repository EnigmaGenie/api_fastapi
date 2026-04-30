from sqlmodel import Session,select
from repository.client_repository import ClientRepository
from fastapi import HTTPException,UploadFile,File,Depends
from schemas.client_schema import *
from pathlib import Path
from models.ClientModels import Client

from math import ceil

class ClientService:

    #creer un client
    @staticmethod
    def create(sesion: Session,client: ClientCreate):
        
        data = Client(email= client.email,numero= client.numero,
        region= client.region,adresse= client.adresse,lieu_livraison= client.lieu_livraison,items= client.items)
        
        client_repo = ClientRepository(session= sesion)
        client_repo.create(data)
        
        return data

    #service pour recuperer les clients avec pagination
    @staticmethod
    def get_clients_paginated(session: Session,page: int,limit: int):
        offset = (page - 1) *limit
        client_repo = ClientRepository(session= session)
        items, total = client_repo.get_clients(offset= offset,limit= limit)
        total_pages = ceil(total / limit)

        return { "items": items,"total": total,"page": page,"limit": limit,"total_pages": total_pages }
        
        