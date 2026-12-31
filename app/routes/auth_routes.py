from fastapi import APIRouter, status, HTTPException

from app.models.token import RefreshTokenRequest
from app.models.user_models import UserResponse, UserCreate, UserLogin
from app.services.refresh_token_service import refresh_access_token
from app.services.user_service import register_user, login_user

auth_router = APIRouter(prefix="/auth", tags=["Authentication"])

@auth_router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate):
    try:
        return register_user(user)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

@auth_router.post("/login")
def login(user: UserLogin):

    try:
        return login_user(user)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error),
            headers={"WWW-Authenticate": "Bearer"}
        )

@auth_router.post("/refresh")
def refresh_token(request: RefreshTokenRequest):

    result = refresh_access_token(request.refresh_token)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )

    return result