from passlib.context import CryptContext
from datetime import datetime, timedelta
from cores.settings import settings
import jwt
import random

class Security:

    def __init__(self):
        self.pwd_context = CryptContext(schemes = ["bcrypt"])

    def hashed_password(self, password: str) -> str:
        return self.pwd_context.hash(password)

    def create_verification_token(self, data: dict) -> str: 

        payload = data.copy()

        payload["exp"] = datetime.utcnow() + timedelta(minutes = settings.ACCESS_MINUTES)

        payload["type"] = "access"

        return jwt.encode(payload, settings.SECRET_KEY, algorithms = [settings.ALGORITHM])


    def generate_otp(self) -> str:
        return str(random.randint(100000,999999))