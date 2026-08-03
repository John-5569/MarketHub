from motor.motor_asyncio import AsyncIOMotorClient
from cores.settings import settings


class DatabaseManager:
    def __init__(self):
        self.client = AsyncIOMotorClient(settings.MONGODB_URI)
        self.db = self.client[settings.DATABASE_NAME]

database = DatabaseManager()


