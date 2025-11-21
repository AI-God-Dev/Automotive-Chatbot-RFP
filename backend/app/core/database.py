"""
Database connection and initialization
"""
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure
from loguru import logger
from app.core.config import settings


class Database:
    """Database connection manager"""
    client: AsyncIOMotorClient = None
    database = None


db = Database()


async def init_db():
    """Initialize database connection"""
    try:
        db.client = AsyncIOMotorClient(settings.DATABASE_URL)
        db.database = db.client.get_database()
        
        # Test connection
        await db.client.admin.command('ping')
        logger.info("Connected to MongoDB successfully")
        
        # Create indexes
        await create_indexes()
        
    except ConnectionFailure as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise


async def close_db():
    """Close database connection"""
    if db.client:
        db.client.close()
        logger.info("Disconnected from MongoDB")


async def create_indexes():
    """Create database indexes for performance"""
    try:
        # Users collection indexes
        users_collection = db.database.users
        await users_collection.create_index("email", unique=True)
        await users_collection.create_index("username", unique=True)
        
        # Conversations collection indexes
        conversations_collection = db.database.conversations
        await conversations_collection.create_index("user_id")
        await conversations_collection.create_index("session_id")
        await conversations_collection.create_index("created_at")
        await conversations_collection.create_index([("user_id", 1), ("created_at", -1)])
        
        # Messages collection indexes
        messages_collection = db.database.messages
        await messages_collection.create_index("conversation_id")
        await messages_collection.create_index("created_at")
        await messages_collection.create_index([("conversation_id", 1), ("created_at", 1)])
        
        # Vehicles collection indexes
        vehicles_collection = db.database.vehicles
        await vehicles_collection.create_index("make")
        await vehicles_collection.create_index("model")
        await vehicles_collection.create_index([("make", 1), ("model", 1)])
        await vehicles_collection.create_index("year")
        
        # Analytics collection indexes
        analytics_collection = db.database.analytics
        await analytics_collection.create_index("event_type")
        await analytics_collection.create_index("timestamp")
        await analytics_collection.create_index([("event_type", 1), ("timestamp", -1)])
        
        logger.info("Database indexes created successfully")
        
    except Exception as e:
        logger.warning(f"Error creating indexes: {e}")


def get_database():
    """Get database instance"""
    return db.database

