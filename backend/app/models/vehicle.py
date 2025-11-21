"""
Vehicle models for automotive knowledge base
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class VehicleBase(BaseModel):
    """Base vehicle model"""
    make: str = Field(..., min_length=1)
    model: str = Field(..., min_length=1)
    year: int = Field(..., ge=1900, le=2100)
    trim: Optional[str] = None
    body_type: Optional[str] = None
    fuel_type: Optional[str] = None
    transmission: Optional[str] = None
    engine: Optional[str] = None
    drivetrain: Optional[str] = None


class VehicleCreate(VehicleBase):
    """Vehicle creation model"""
    specifications: Optional[Dict[str, Any]] = None
    features: Optional[List[str]] = None
    pricing: Optional[Dict[str, Any]] = None
    description: Optional[str] = None


class VehicleUpdate(BaseModel):
    """Vehicle update model"""
    specifications: Optional[Dict[str, Any]] = None
    features: Optional[List[str]] = None
    pricing: Optional[Dict[str, Any]] = None
    description: Optional[str] = None


class Vehicle(VehicleBase):
    """Vehicle response model"""
    id: str
    specifications: Optional[Dict[str, Any]] = None
    features: Optional[List[str]] = None
    pricing: Optional[Dict[str, Any]] = None
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class VehicleSearch(BaseModel):
    """Vehicle search request"""
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    body_type: Optional[str] = None
    fuel_type: Optional[str] = None
    min_year: Optional[int] = None
    max_year: Optional[int] = None
    limit: int = Field(default=20, ge=1, le=100)

