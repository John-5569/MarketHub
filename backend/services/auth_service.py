from models.AuthSchemas import UserRegister
from fastapi import HTTPException
from cores.Settings import Settings
from cores.Security import Security
from cores.Email import EmailService
from repositories.UserRepository import UserRepository

class AuthService:

    def __init__(self, userRepo: UserRepository, settings: Settings, security: Security, emailService: EmailService):
        self.userRepo = userRepo
        self.settings = settings
        self.security = security
        self.emailService = emailService

    async def register(self, user: UserRegister):

        existing = await self.userRepo.findByEmail(user.email)

        if existing:
            raise HTTPException(404,"Email already exists")

        hashPassword: str = self.security.hashedPassword(user.password)

        token: str = self.security.createVerificationToken({"sub": user.email})

        await self.userRepo.createUser(
            {
                "name": user.name,
                "email": user.email,
                "password": hashPassword,
                "verificationToken": token,
                "isVerified": False,
                "role":user.role 
            }
        )

        VERIFY_LINK: str = self.settings.VERIFY_LINK

        await self.emailService.sendVerificationEmail(user.email, f"{VERIFY_LINK}/{token}")

        return {"message":"User Registered Successfully, Please Verify Email."}
