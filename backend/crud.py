from db import users_collection
from models import User, UserCreate
from bson import ObjectId

async def create_user(name: str, email: str):
    user_doc = {"name": name, "email": email}
    result = await users_collection.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return User(id=str(user_doc["_id"]), name=user_doc["name"], email=user_doc["email"])

async def get_users():
    users_cursor = users_collection.find()
    users = []
    async for user_doc in users_cursor:
        users.append(User(id=str(user_doc["_id"]), name=user_doc["name"], email=user_doc["email"]))
    return users
