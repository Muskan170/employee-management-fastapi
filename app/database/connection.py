from pymongo import MongoClient # MongoClient is the class PyMongo provides to communicate with MongoDB.
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")

DATABASE_NAME = os.getenv("DATABASE_NAME")

client = MongoClient(MONGO_URL) # creates a MongoDB client that manages communication with your server.

db = client[DATABASE_NAME] # selects the database we created in Compass.

employee_collection = db["Employees"] # gives us access to the employee collection.

user_collection = db["users"]

refresh_token_collection = db["refresh_tokens"]

user_collection.create_index("email", unique=True) # A unique index additionally ensures that no two documents can have the same indexed value.