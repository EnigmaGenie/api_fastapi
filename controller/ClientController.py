
#Importation des services
from service.ClientService import *
from schemas.client_schema import *
from fastapi import UploadFile,Depends,status
from sqlmodel import Session
class ClientController:

    @staticmethod
    def create_client(session: Session,data: ClientCreate ):
        a = ClientService.create(sesion= session,client= data)
        return {"message": "Enregistre","v": a}

    #controller pour la pagination
    @staticmethod
    def get_all(session: Session,page: int,limit: int):
        return ClientService.get_clients_paginated(session= session,page= page,limit= limit)
        
        