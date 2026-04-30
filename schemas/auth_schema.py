from pydantic import BaseModel, EmailStr

#schema de connexion
class LoginRequest(BaseModel):
    email: EmailStr
    mtp: str

#schema du token

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"