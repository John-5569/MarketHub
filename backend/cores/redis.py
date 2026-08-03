from redis.asyncio import redis

class RedisClient:

    def __init__(self):
        self.redis = redis.Redis(
            host = "",
            port = 6379,
            decode_responses = True
        )

    async def connect(self) -> None:
        await self.redis.ping()

    async def close(self) -> None:
        await self.redis.close()

    async def save_otp(self, phone_number: str, otp: str, expire: int = 300) -> None:
        await self.redis.setex(f"otp:{phone_number}", expire, otp)

    async def get_otp(self, phone_number: str) -> str:
        return await self.redis.get(f"otp:{phone_number}")

    async def delete_otp(self, phone_number: str) -> None:
        await self.redis.delete(f"otp:{phone_number}")
    

redis_client: RedisClient = RedisClient()

