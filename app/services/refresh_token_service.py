from datetime import datetime, timezone, timedelta

from app.auth.jwt_handler import create_access_token
from app.auth.refresh_token_handler import generate_refresh_token, hash_refresh_token
from app.repositories import refresh_token_repository, user_repository

REFRESH_TOKEN_EXPIRE_DAYS = 7

def create_refresh_token(user_id: str):
    # Generate the actual refresh token
    refresh_token = generate_refresh_token()

    # Hash the token before storing it
    token_hash = hash_refresh_token(refresh_token)

    # Calculate creation and expiry timestamps
    created_at = datetime.now(timezone.utc)
    expires_at = created_at + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)

    # Prepare the document for MongoDB
    refresh_token_data = {
        "user_id": user_id,
        "token_hash": token_hash,
        "created_at": created_at,
        "expires_at": expires_at,
        "revoked": False
    }

    # Store the document
    refresh_token_repository.create(refresh_token_data)

    # Return the original token, not its hash
    return refresh_token

def refresh_access_token(refresh_token: str):
    # 1. Hash the incoming refresh token
    token_hash = hash_refresh_token(refresh_token)

    # 2. Find the token in MongoDB
    stored_token = refresh_token_repository.find_by_token_hash(token_hash)

    if stored_token is None:
        return None

    # 3. Check whether the token has been revoked
    if stored_token["revoked"]:
        return None

    # 4. Check expiration
    expires_at = stored_token["expires_at"]

    # PyMongo may return naive UTC datetimes by default
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if expires_at <= datetime.now(timezone.utc):
        return None

    # 5. Retrieve the user
    user = user_repository.find_by_id(stored_token["user_id"])

    if user is None:
        return None

    # 6. Revoke the old refresh token
    revoked = refresh_token_repository.revoke(token_hash)

    if not revoked:
        return None

    # 7. Generate a replacement refresh token
    new_refresh_token = create_refresh_token(str(user["_id"]))

    # 8. Generate a new access token
    access_token = create_access_token({
        "sub": str(user["_id"]),
        "role": user["role"]
    })

    return {
        "access_token": access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer"
    }

def logout(refresh_token: str):

    # Hash the incoming refresh token
    token_hash = hash_refresh_token(refresh_token)

    # Revoke the refresh token in MongoDB
    return refresh_token_repository.revoke(token_hash)
