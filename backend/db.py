import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.environ.get('MONGODB_URL', 'mongodb://localhost:27017')

client = AsyncIOMotorClient(MONGODB_URL)
db = client['practice_db']
users_collection = db['users']
