
from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional,List

class ClientProduitJSON(BaseModel):
    id: int
    titre: str
    prix: int
    quantite: int
    total: int


class ClientCreate(BaseModel):
    email: EmailStr
    numero: int
    region: str 
    adresse: str 
    lieu_livraison: str 
    items: List = []


class ClientRead(BaseModel):
    id: int
    email: EmailStr
    numero: int
    region: str 
    adresse: str 
    lieu_livraison: str 
    items: List = []

