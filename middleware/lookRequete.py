
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

class LookRequete(BaseHTTPMiddleware):
    async def dispatch(self,request: Request,call_next):
        print(f"Requete recue: {request.method} {request.url.path}")
        response = await call_next(request)
        print(f"Reponse envoyée: {response.status_code}")
        return response