import hashlib
import secrets

def generate_refresh_token() -> str:
    return secrets.token_urlsafe(64) # Generates a cryptographically secure random token. It is not a JWT. It is simply a random string.

def hash_refresh_token(refresh_token: str) -> str:
    return hashlib.sha256(refresh_token.encode()).hexdigest() # This converts the original token into a SHA-256 hash.