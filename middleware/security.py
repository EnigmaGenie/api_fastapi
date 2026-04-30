import os
import jwt
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from dotenv import load_dotenv

load_dotenv()

ALGORITHM= os.getenv("ALGORITHM")
SECRET_KEY = os.getenv("SECRET_KEY")
security = HTTPBearer() #recuperer le token

def security_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,SECRET_KEY,algorithms=[ALGORITHM]
        )
        return True
    except jwt.ExpiredSignatureError:
        raise ValueError('Token Expirer')
    except jwt.InvalidTokenError:
        raise ValueError('Token Invalide')
    
