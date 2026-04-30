import os
from dotenv import load_dotenv
import jwt
from datetime import datetime,timedelta,timezone

#chargement des variables d'environement
load_dotenv()

ALGORITHM= os.getenv("ALGORITHM")
SECRET_KEY = os.getenv("SECRET_KEY")
ACCES_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCES_TOKEN_EXPIRE_MINUTES"))

#la creation du token
def create_jwt(user_id: int):
    expires = datetime.now(timezone.utc) + timedelta(minutes= ACCES_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(user_id),"exp": expires,"iat": datetime.now(timezone.utc)
    }
    token = jwt.encode(payload,SECRET_KEY,algorithm= ALGORITHM)
    return token

#le decodage du token
def decode_jwt(token: str):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token Expirer")
    except jwt.InvalidTokenError:
        raise Exception("Token Invalide")

