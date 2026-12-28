from bson import ObjectId
from bson.errors import InvalidId
from fastapi.logger import logger
from pymongo.errors import PyMongoError

from app.database.connection import employee_collection

def serialize_employee(employee):
    employee["id"] = str(employee.pop("_id"))
    return employee

def find_all():
    try:
        employees = employee_collection.find()
        return [serialize_employee(employee) for employee in employees]
    except PyMongoError as e:
        print(f"Database error: {e}")
        raise

def insert(employee_data: dict):
    try:
        result = employee_collection.insert_one(employee_data)
        new_employee = employee_collection.find_one({"_id": result.inserted_id})
        return serialize_employee(new_employee)
    except PyMongoError as e:
        print(f"Database error: {e}")
        raise

def update(employee_id: str, employee_data: dict):
    try:
        object_id = ObjectId(employee_id)
    except (InvalidId, TypeError):
        raise ValueError("Invalid employee id format")
    try:
        result = employee_collection.update_one(
            {"_id": object_id},
            {"$set": employee_data}
        )

        if result.matched_count == 0:
            return None
        updated_employee = employee_collection.find_one({"_id": object_id})

        return serialize_employee(updated_employee)
    except PyMongoError as e:
        # print(f"Database error: {e}")
        logger.info(f"Database error: {e}")
        raise

def delete(employee_id: str):
    try:
        object_id = ObjectId(employee_id)
    except (InvalidId, TypeError):
        raise ValueError("Invalid employee id format")
    try:
        employee = employee_collection.find_one({"_id": object_id})

        if employee is None:
            return None

        employee_collection.delete_one({"_id": object_id})

        return serialize_employee(employee)
    except PyMongoError as e:
        print(f"Database error: {e}")
        raise