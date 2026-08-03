from redis.asyncio import redis

class RedisClient:

    def __init__(self):
        self.redis = redis.Redis(
            host = "",
            port = 6379,
            decode_responses = True
        )

    async def connect(self):
        await self.redis.ping()

    async def close(self):
        await self.redis.close()


redis_client: RedisClient = RedisClient()

