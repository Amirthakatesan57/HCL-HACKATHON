import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.context import CryptContext
import os
from dotenv import load_dotenv

load_dotenv()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
MONGODB_URL = os.getenv("MONGODB_URL")

async def seed():
    client = AsyncIOMotorClient(MONGODB_URL)
    db = client.healthguard
    
    # Clear existing
    await db.users.delete_many({})
    
    # Create Patient
    await db.users.insert_one({
        "email": "patient@healthguard.com",
        "password": pwd_context.hash("Test1234"),
        "role": "patient",
        "full_name": "John Doe",
        "allergies": "Peanuts",
        "medications": "None",
        "created_at": "2025-01-01"
    })
    
    # Create Provider
    await db.users.insert_one({
        "email": "provider@healthguard.com",
        "password": pwd_context.hash("Test1234"),
        "role": "provider",
        "full_name": "Dr. Smith",
        "created_at": "2025-01-01"
    })
    
    print("✅ Database Seeded Successfully!")
    client.close()

if __name__ == "__main__":
    asyncio.run(seed())