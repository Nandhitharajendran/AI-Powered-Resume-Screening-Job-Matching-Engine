from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.user_schema import UserCreate, UserLogin
from app.models.user_model import User
from app.services.email_service import send_email
from app.utils.auth import hash_password, verify_password, create_token

router = APIRouter()

@router.post("/register")
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):

    new_user = User(
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    await db.commit()

    await send_email(
        user.email,
        "Welcome to AI Resume Platform",
        "Your account has been created successfully."
    )

    return {"message": "User registered successfully"}


@router.post("/login")
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):

    token = create_token({"email": user.email})

    await send_email(
        user.email,
        "Login Alert",
        "You have successfully logged in to the AI Resume Platform."
    )

    return {"access_token": token}