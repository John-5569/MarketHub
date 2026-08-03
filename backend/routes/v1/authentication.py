from fastapi import APIRouter
from models.AuthSchemas import UserRegister
from cores.Database import getDB, AsyncIOMotorClient
from repositories.UserRepository import UserRepository
from services.AuthService import AuthService

router = APIRouter(prefix = "/auth", tags = ["authentication"])

@router.post("/register")
async def register(user: UserRegister):

    db: AsyncIOMotorClient = getDB()
    userRepo: UserRepository = UserRepository(db)
    authService: AuthService = AuthService(userRepo)

    return await authService.register(user)




