"""
Script to seed the database with sample vehicle data
"""
import asyncio
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings
from loguru import logger


SAMPLE_VEHICLES = [
    {
        "make": "Toyota",
        "model": "Camry",
        "year": 2024,
        "trim": "LE",
        "body_type": "Sedan",
        "fuel_type": "Gasoline",
        "transmission": "Automatic",
        "engine": "2.5L I4",
        "drivetrain": "FWD",
        "description": "The Toyota Camry is a reliable midsize sedan known for its comfort, fuel efficiency, and advanced safety features.",
        "specifications": {
            "horsepower": 203,
            "mpg_city": 28,
            "mpg_highway": 39,
            "seating": 5,
            "cargo_space": 15.1,
        },
        "features": [
            "Toyota Safety Sense 2.5+",
            "Apple CarPlay",
            "Android Auto",
            "Blind Spot Monitor",
            "Adaptive Cruise Control",
        ],
        "pricing": {
            "msrp": 26220,
            "currency": "USD",
        },
    },
    {
        "make": "Toyota",
        "model": "RAV4",
        "year": 2024,
        "trim": "XLE",
        "body_type": "SUV",
        "fuel_type": "Hybrid",
        "transmission": "CVT",
        "engine": "2.5L I4 Hybrid",
        "drivetrain": "AWD",
        "description": "The Toyota RAV4 Hybrid offers excellent fuel economy, spacious interior, and advanced safety technology.",
        "specifications": {
            "horsepower": 219,
            "mpg_city": 41,
            "mpg_highway": 38,
            "seating": 5,
            "cargo_space": 37.6,
        },
        "features": [
            "Toyota Safety Sense 2.5+",
            "All-Wheel Drive",
            "Power Liftgate",
            "Wireless Charging",
            "Panoramic Moonroof",
        ],
        "pricing": {
            "msrp": 32425,
            "currency": "USD",
        },
    },
    {
        "make": "Ford",
        "model": "F-150",
        "year": 2024,
        "trim": "XLT",
        "body_type": "Truck",
        "fuel_type": "Gasoline",
        "transmission": "Automatic",
        "engine": "3.5L V6 EcoBoost",
        "drivetrain": "4WD",
        "description": "The Ford F-150 is America's best-selling truck, known for its powerful engines and impressive towing capacity.",
        "specifications": {
            "horsepower": 400,
            "mpg_city": 18,
            "mpg_highway": 24,
            "seating": 6,
            "towing_capacity": 11000,
        },
        "features": [
            "Co-Pilot360 Assist",
            "Pro Power Onboard",
            "360-Degree Camera",
            "Trailer Backup Assist",
            "Bed Utility Package",
        ],
        "pricing": {
            "msrp": 45260,
            "currency": "USD",
        },
    },
    {
        "make": "Honda",
        "model": "Civic",
        "year": 2024,
        "trim": "EX",
        "body_type": "Sedan",
        "fuel_type": "Gasoline",
        "transmission": "CVT",
        "engine": "2.0L I4",
        "drivetrain": "FWD",
        "description": "The Honda Civic is a compact sedan known for its reliability, fuel efficiency, and sporty design.",
        "specifications": {
            "horsepower": 158,
            "mpg_city": 31,
            "mpg_highway": 40,
            "seating": 5,
            "cargo_space": 14.8,
        },
        "features": [
            "Honda Sensing",
            "Apple CarPlay",
            "Android Auto",
            "HondaLink",
            "Remote Engine Start",
        ],
        "pricing": {
            "msrp": 25850,
            "currency": "USD",
        },
    },
    {
        "make": "Tesla",
        "model": "Model Y",
        "year": 2024,
        "trim": "Long Range",
        "body_type": "SUV",
        "fuel_type": "Electric",
        "transmission": "Single-Speed",
        "engine": "Dual Motor",
        "drivetrain": "AWD",
        "description": "The Tesla Model Y is an all-electric SUV with impressive range, acceleration, and autopilot capabilities.",
        "specifications": {
            "horsepower": 384,
            "range": 330,
            "acceleration_0_60": 4.8,
            "seating": 5,
            "cargo_space": 76,
        },
        "features": [
            "Autopilot",
            "Full Self-Driving Capability",
            "Supercharging",
            "Over-the-Air Updates",
            "Panoramic Glass Roof",
        ],
        "pricing": {
            "msrp": 48490,
            "currency": "USD",
        },
    },
    {
        "make": "BMW",
        "model": "3 Series",
        "year": 2024,
        "trim": "330i",
        "body_type": "Sedan",
        "fuel_type": "Gasoline",
        "transmission": "Automatic",
        "engine": "2.0L I4 Turbo",
        "drivetrain": "RWD",
        "description": "The BMW 3 Series combines luxury, performance, and advanced technology in a sporty sedan.",
        "specifications": {
            "horsepower": 255,
            "mpg_city": 26,
            "mpg_highway": 36,
            "seating": 5,
            "cargo_space": 17.0,
        },
        "features": [
            "BMW Live Cockpit Professional",
            "Apple CarPlay",
            "BMW ConnectedDrive",
            "Parking Assistant",
            "Premium Sound System",
        ],
        "pricing": {
            "msrp": 43450,
            "currency": "USD",
        },
    },
    {
        "make": "Chevrolet",
        "model": "Equinox",
        "year": 2024,
        "trim": "LT",
        "body_type": "SUV",
        "fuel_type": "Gasoline",
        "transmission": "Automatic",
        "engine": "1.5L I4 Turbo",
        "drivetrain": "FWD",
        "description": "The Chevrolet Equinox is a versatile compact SUV with modern technology and efficient performance.",
        "specifications": {
            "horsepower": 175,
            "mpg_city": 26,
            "mpg_highway": 31,
            "seating": 5,
            "cargo_space": 29.9,
        },
        "features": [
            "Chevy Safety Assist",
            "Chevy Infotainment 3 Plus",
            "Wi-Fi Hotspot",
            "Rear Camera Mirror",
            "Power Liftgate",
        ],
        "pricing": {
            "msrp": 28995,
            "currency": "USD",
        },
    },
]


async def seed_vehicles():
    """Seed the database with sample vehicles"""
    try:
        client = AsyncIOMotorClient(settings.DATABASE_URL)
        db = client.get_database()
        
        vehicles_collection = db.vehicles
        
        # Clear existing vehicles (optional)
        # await vehicles_collection.delete_many({})
        
        # Add created_at and updated_at to each vehicle
        for vehicle in SAMPLE_VEHICLES:
            vehicle["created_at"] = datetime.utcnow()
            vehicle["updated_at"] = datetime.utcnow()
        
        # Insert vehicles
        result = await vehicles_collection.insert_many(SAMPLE_VEHICLES)
        logger.info(f"Successfully seeded {len(result.inserted_ids)} vehicles")
        
        # Print inserted vehicle makes and models
        for vehicle in SAMPLE_VEHICLES:
            logger.info(f"  - {vehicle['year']} {vehicle['make']} {vehicle['model']}")
        
        client.close()
        
    except Exception as e:
        logger.error(f"Error seeding vehicles: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(seed_vehicles())

