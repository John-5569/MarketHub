
class UserRepository:

    def __init__(self, db):
        self.user_collection = db["users"]

    async def find_by_email(self, email: str) -> dict:

        return await self.user_collection.find_one({"email": email})

    async def create_user(self, data: dict) -> None:

        await self.user_collection.insert_one(data)