from pymongo.errors import DuplicateKeyError

from app.auth.jwt_handler import create_access_token
from app.models.user_models import UserCreate, UserLogin
from app.repositories import user_repository
from app.auth.password import hash_password, verify_password
from app.services.refresh_token_service import create_refresh_token


def register_user(user: UserCreate):
    # Normalize email
    email = str(user.email).strip().lower()

    # Check whether user already exists
    existing_user = user_repository.find_by_email(email)

    if existing_user:
        raise ValueError("Email already registered")

    # Hash the password
    hashed_password = hash_password(user.password)

    # Prepare user document
    user_data = {
        "name": user.name,
        "email": email,
        "password": hashed_password,
        "role": "employee"
    }

    try:
        # Save user in MongoDB
        user_id = user_repository.create(user_data)

    except DuplicateKeyError:
        raise ValueError("Email already registered")

    return {
        "id": user_id,
        "name": user.name,
        "email": email,
        "role": "employee"
    }

def login_user(user: UserLogin):

    email = str(user.email).strip().lower()

    # Find user in MongoDB
    existing_user = user_repository.find_by_email(email)

    if existing_user is None:
        raise ValueError("Invalid email or password")

    # Verify submitted password
    is_password_valid = verify_password(
        user.password,
        existing_user["password"]
    )

    if not is_password_valid:
        raise ValueError("Invalid email or password")

    # Generate JWT
    access_token = create_access_token({
        "sub": str(existing_user["_id"]),
        "role": existing_user["role"]
    })

    # Generate refresh token
    refresh_token = create_refresh_token(str(existing_user["_id"]))

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

