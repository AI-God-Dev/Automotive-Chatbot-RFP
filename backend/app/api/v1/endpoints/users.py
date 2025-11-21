"""
User management endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from datetime import datetime
from app.models.user import User, UserUpdate
from app.api.dependencies import get_current_user
from app.core.database import get_database
from bson import ObjectId

router = APIRouter()


@router.get("/", response_model=List[User])
async def get_users(
    current_user: User = Depends(get_current_user),
    limit: int = 20,
    skip: int = 0,
):
    """Get all users (admin only)"""
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    
    try:
        db = get_database()
        cursor = db.users.find().skip(skip).limit(limit)
        users = await cursor.to_list(length=limit)
        
        result = []
        for user in users:
            user["id"] = str(user["_id"])
            del user["_id"]
            if "hashed_password" in user:
                del user["hashed_password"]
            result.append(User(**user))
        
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting users: {str(e)}"
        )


@router.get("/{user_id}", response_model=User)
async def get_user(
    user_id: str,
    current_user: User = Depends(get_current_user),
):
    """Get user by ID"""
    if current_user.role != "admin" and str(current_user.id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    try:
        db = get_database()
        user = await db.users.find_one({"_id": ObjectId(user_id)})
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        user["id"] = str(user["_id"])
        del user["_id"]
        if "hashed_password" in user:
            del user["hashed_password"]
        
        return User(**user)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting user: {str(e)}"
        )


@router.patch("/{user_id}", response_model=User)
async def update_user(
    user_id: str,
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
):
    """Update user"""
    if current_user.role != "admin" and str(current_user.id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    try:
        db = get_database()
        update_data = user_update.model_dump(exclude_unset=True)
        update_data["updated_at"] = datetime.utcnow()
        
        result = await db.users.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Return updated user
        user = await db.users.find_one({"_id": ObjectId(user_id)})
        user["id"] = str(user["_id"])
        del user["_id"]
        if "hashed_password" in user:
            del user["hashed_password"]
        
        return User(**user)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating user: {str(e)}"
        )

