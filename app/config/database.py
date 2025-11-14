from motor.motor_asyncio import AsyncIOMotorClient
from app.config.settings import settings


class Database:
    """MongoDB database connection manager."""
    
    client: AsyncIOMotorClient = None
    
    @classmethod
    async def connect_db(cls):
        """Connect to MongoDB database."""
        cls.client = AsyncIOMotorClient(settings.mongodb_url)
        print(f"Connected to MongoDB at {settings.mongodb_url}")
    
    @classmethod
    async def close_db(cls):
        """Close MongoDB database connection."""
        if cls.client:
            cls.client.close()
            print("Closed MongoDB connection")
    
    @classmethod
    def get_database(cls):
        """Get database instance."""
        return cls.client[settings.database_name]
    
    @classmethod
    def get_collection(cls, collection_name: str):
        """Get collection from database."""
        db = cls.get_database()
        return db[collection_name]


# Database instance
db = Database()
