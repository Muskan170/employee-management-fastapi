from bson import ObjectId
from bson.errors import InvalidId

from app.database.connection import user_collection

def find_by_email(email: str):
    return user_collection.find_one({"email": email})

def create(user_data: dict):
    result = user_collection.insert_one((user_data))

    return str(result.inserted_id)

def find_by_id(user_id: str):

    try:
        object_id = ObjectId(user_id)
    except InvalidId:
        return None

    return user_collection.find_one({"_id": object_id})