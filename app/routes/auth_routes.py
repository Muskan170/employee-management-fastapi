from fastapi import APIRouter, status, HTTPException, Response, Cookie

from app.models.token import RefreshTokenRequest
from app.models.user_models import UserResponse, UserCreate, UserLogin
from app.services.refresh_token_service import refresh_access_token, logout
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
def login(user: UserLogin, response: Response):

    result = login_user(user)

    response.set_cookie(
        key="refresh_token",
        value=result["refresh_token"],
        httponly=True,
        secure=False,
        samesite="lax",
        path="/auth",
        max_age=7 * 24 * 60 * 60
    )

    print("COOKIE HEADER:", response.headers.get("set-cookie"))

    return {
        "access_token": result["access_token"],
        "token_type": "bearer"
    }


@auth_router.post("/refresh")
def refresh_token(response: Response, refresh_token: str = Cookie(...)):

    # refresh_token: str = Cookie(...) -> It tells FastAPI that look for a cookie named refresh_token, extract its value, pass that value in this function
    result = refresh_access_token(refresh_token)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )

    response.set_cookie(
        key="refresh_token",
        value=result["refresh_token"],
        httponly=True,
        secure=False,
        samesite="lax",
        path="/auth",
        max_age=7 * 24 * 60 * 60
    )

    return {
        "access_token": result["access_token"],
        "token_type": "bearer"
    }

@auth_router.post("/logout")
def logout_user(response: Response, refresh_token: str = Cookie(...)):
    revoked = logout(refresh_token)

    if not revoked:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or already revoked refresh token"
        )

    response.delete_cookie(
        key="refresh_token",
        path="/auth",
        httponly=True,
        secure=False,
        samesite="lax"
    )

    return {"message": "Successfully logged out"}