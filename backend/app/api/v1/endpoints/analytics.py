"""
Analytics endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import Optional
from datetime import datetime, timedelta
from app.models.user import User
from app.api.dependencies import get_current_user
from app.core.database import get_database

router = APIRouter()


@router.get("/stats")
async def get_analytics_stats(
    current_user: User = Depends(get_current_user),
    days: int = Query(default=7, ge=1, le=365),
):
    """
    Get analytics statistics
    
    - **days**: Number of days to analyze (default: 7)
    """
    try:
        if current_user.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Admin access required"
            )
        
        db = get_database()
        start_date = datetime.utcnow() - timedelta(days=days)
        
        # Total messages
        total_messages = await db.messages.count_documents({
            "created_at": {"$gte": start_date}
        })
        
        # Total conversations
        total_conversations = await db.conversations.count_documents({
            "created_at": {"$gte": start_date}
        })
        
        # Total users
        total_users = await db.users.count_documents({
            "created_at": {"$gte": start_date}
        })
        
        # Messages per day
        pipeline = [
            {
                "$match": {
                    "created_at": {"$gte": start_date}
                }
            },
            {
                "$group": {
                    "_id": {
                        "$dateToString": {
                            "format": "%Y-%m-%d",
                            "date": "$created_at"
                        }
                    },
                    "count": {"$sum": 1}
                }
            },
            {"$sort": {"_id": 1}}
        ]
        
        messages_per_day = []
        async for doc in db.messages.aggregate(pipeline):
            messages_per_day.append({
                "date": doc["_id"],
                "count": doc["count"]
            })
        
        return {
            "period_days": days,
            "total_messages": total_messages,
            "total_conversations": total_conversations,
            "total_users": total_users,
            "messages_per_day": messages_per_day,
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting analytics: {str(e)}"
        )

