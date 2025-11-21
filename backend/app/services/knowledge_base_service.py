"""
Knowledge base service for vehicle information
"""
from typing import List, Dict, Any, Optional
from loguru import logger
from app.core.database import get_database


class KnowledgeBaseService:
    """Knowledge base service for searching vehicle information"""
    
    def __init__(self):
        self.db = get_database()
    
    async def search(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search knowledge base for relevant vehicle information
        
        Args:
            query: Search query
            limit: Maximum number of results
            
        Returns:
            List of relevant vehicle information
        """
        try:
            # Simple text search in MongoDB
            search_terms = query.lower().split()
            
            # Build search query
            search_query = {
                "$or": [
                    {"make": {"$regex": term, "$options": "i"}} for term in search_terms
                ] + [
                    {"model": {"$regex": term, "$options": "i"}} for term in search_terms
                ] + [
                    {"description": {"$regex": term, "$options": "i"}} for term in search_terms
                ] + [
                    {"body_type": {"$regex": term, "$options": "i"}} for term in search_terms
                ]
            }
            
            # Search vehicles collection
            cursor = self.db.vehicles.find(search_query).limit(limit)
            results = await cursor.to_list(length=limit)
            
            # Convert ObjectId to string
            for result in results:
                result["id"] = str(result["_id"])
                del result["_id"]
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching knowledge base: {e}")
            return []
    
    async def get_vehicle_by_id(self, vehicle_id: str) -> Optional[Dict[str, Any]]:
        """Get vehicle by ID"""
        try:
            from bson import ObjectId
            vehicle = await self.db.vehicles.find_one({"_id": ObjectId(vehicle_id)})
            if vehicle:
                vehicle["id"] = str(vehicle["_id"])
                del vehicle["_id"]
            return vehicle
        except Exception as e:
            logger.error(f"Error getting vehicle: {e}")
            return None
    
    async def add_vehicle(self, vehicle_data: Dict[str, Any]) -> str:
        """Add vehicle to knowledge base"""
        try:
            from datetime import datetime
            vehicle_data["created_at"] = datetime.utcnow()
            vehicle_data["updated_at"] = datetime.utcnow()
            
            result = await self.db.vehicles.insert_one(vehicle_data)
            return str(result.inserted_id)
        except Exception as e:
            logger.error(f"Error adding vehicle: {e}")
            raise

