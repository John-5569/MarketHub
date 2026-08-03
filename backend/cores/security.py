from passlib.context import CryptContext
from datetime import datetime, timedelta
from cores.Settings import Settings
import jwt


class Security:

    def __init__(self):
        self.pwdContext = CryptContext(schemes = ["bcrypt"])
        self.settings: Settings = Settings()

    def hashedPassword(self, password: str) -> str:
        return self.pwdContext.hash(password)

    def createVerificationToken(self, data: dict) -> str: 

        payload = data.copy()

        payload["exp"] = datetime.utcnow() + timedelta(minutes = self.settings.ACCESS_MINUTES)

        payload["type"] = "access"

        return jwt.encode(payload, self.settings.SECRET_KEY, algorithms = [self.settings.ALGORITHM])