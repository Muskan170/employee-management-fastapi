from datetime import datetime, timezone

from app.database.connection import refresh_token_collection

def create(refresh_token_data: dict):
    result = refresh_token_collection.insert_one(refresh_token_data)
    return result.inserted_id

def find_by_token_hash(token_hash: str):
    return refresh_token_collection.find_one({
        'token_hash': token_hash
    })

def revoke(token_hash: str):
    result = refresh_token_collection.update_one(
        {"token_hash": token_hash, "revoked": False},
        {
            "$set": {
                "revoked": True,
                "revoked_at": datetime.now(timezone.utc)
            }
        }
    )

    return result.modified_count == 1