from fastapi import APIRouter, HTTPException

from app.models.user import User
from app.schemas.user import UserRegister, UserLogin
from app.utils.hash import hash_password, verify_password
from app.utils.jwt import create_access_token

router = APIRouter(tags=["Authentication"])


@router.post("/register")
async def register(user: UserRegister):

    existing_user = await User.find_one(User.email == user.email)

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hash_password(user.password),
        phone=user.phone
    )

    await new_user.insert()

    return {
        "message": "User registered successfully"
    }
@router.post("/login")
async def login(user: UserLogin):

    existing_user = await User.find_one(User.email == user.email)

    if not existing_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(user.password, existing_user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token({"sub": existing_user.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }