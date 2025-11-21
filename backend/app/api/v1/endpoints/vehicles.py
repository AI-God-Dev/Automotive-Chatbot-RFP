"""
Vehicle endpoints
"""
from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from app.models.vehicle import Vehicle, VehicleCreate, VehicleUpdate, VehicleSearch
from app.services.knowledge_base_service import KnowledgeBaseService
from app.core.database import get_database
from bson import ObjectId
from datetime import datetime

router = APIRouter()


@router.get("/", response_model=List[Vehicle])
async def search_vehicles(
    make: Optional[str] = None,
    model: Optional[str] = None,
    year: Optional[int] = None,
    body_type: Optional[str] = None,
    fuel_type: Optional[str] = None,
    min_year: Optional[int] = None,
    max_year: Optional[int] = None,
    limit: int = Query(default=20, ge=1, le=100),
):
    """
    Search for vehicles
    
    - **make**: Vehicle make (e.g., Toyota, Ford)
    - **model**: Vehicle model
    - **year**: Specific year
    - **body_type**: Body type (e.g., SUV, Sedan, Truck)
    - **fuel_type**: Fuel type (e.g., Gasoline, Electric, Hybrid)
    - **min_year**: Minimum year
    - **max_year**: Maximum year
    - **limit**: Maximum number of results
    """
    try:
        db = get_database()
        query = {}
        
        if make:
            query["make"] = {"$regex": make, "$options": "i"}
        if model:
            query["model"] = {"$regex": model, "$options": "i"}
        if year:
            query["year"] = year
        if body_type:
            query["body_type"] = {"$regex": body_type, "$options": "i"}
        if fuel_type:
            query["fuel_type"] = {"$regex": fuel_type, "$options": "i"}
        if min_year or max_year:
            year_query = {}
            if min_year:
                year_query["$gte"] = min_year
            if max_year:
                year_query["$lte"] = max_year
            query["year"] = year_query
        
        cursor = db.vehicles.find(query).limit(limit)
        vehicles = await cursor.to_list(length=limit)
        
        # Convert to response models
        result = []
        for vehicle in vehicles:
            vehicle["id"] = str(vehicle["_id"])
            del vehicle["_id"]
            result.append(Vehicle(**vehicle))
        
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error searching vehicles: {str(e)}"
        )


@router.get("/{vehicle_id}", response_model=Vehicle)
async def get_vehicle(vehicle_id: str):
    """Get vehicle by ID"""
    try:
        db = get_database()
        vehicle = await db.vehicles.find_one({"_id": ObjectId(vehicle_id)})
        
        if not vehicle:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehicle not found"
            )
        
        vehicle["id"] = str(vehicle["_id"])
        del vehicle["_id"]
        return Vehicle(**vehicle)
        
    except Exception as e:
        if isinstance(e, HTTPException):
            raise
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting vehicle: {str(e)}"
        )


@router.post("/", response_model=Vehicle, status_code=status.HTTP_201_CREATED)
async def create_vehicle(vehicle: VehicleCreate):
    """Create a new vehicle entry"""
    try:
        db = get_database()
        vehicle_dict = vehicle.model_dump()
        vehicle_dict["created_at"] = datetime.utcnow()
        vehicle_dict["updated_at"] = datetime.utcnow()
        
        result = await db.vehicles.insert_one(vehicle_dict)
        vehicle_dict["id"] = str(result.inserted_id)
        
        return Vehicle(**vehicle_dict)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating vehicle: {str(e)}"
        )


@router.get("/makes/list")
async def get_makes():
    """Get list of all vehicle makes"""
    try:
        db = get_database()
        makes = await db.vehicles.distinct("make")
        return {"makes": sorted(makes)}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting makes: {str(e)}"
        )

