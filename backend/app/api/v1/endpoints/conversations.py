"""
Conversation endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from app.models.chat import Conversation, ConversationHistory
from app.models.user import User
from app.api.dependencies import get_current_user, get_optional_user
from app.core.database import get_database
from bson import ObjectId

router = APIRouter()


@router.get("/", response_model=List[Conversation])
async def get_conversations(
    current_user: Optional[User] = Depends(get_optional_user),
    limit: int = 20,
    skip: int = 0,
):
    """Get user's conversations"""
    try:
        db = get_database()
        query = {}
        
        if current_user:
            query["user_id"] = str(current_user.id)
        
        cursor = db.conversations.find(query).sort("updated_at", -1).skip(skip).limit(limit)
        conversations = await cursor.to_list(length=limit)
        
        result = []
        for conv in conversations:
            # Get message count
            message_count = await db.messages.count_documents(
                {"conversation_id": str(conv["_id"])}
            )
            
            conv["id"] = str(conv["_id"])
            conv["message_count"] = message_count
            del conv["_id"]
            result.append(Conversation(**conv))
        
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting conversations: {str(e)}"
        )


@router.get("/{conversation_id}", response_model=ConversationHistory)
async def get_conversation(
    conversation_id: str,
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Get conversation by ID with messages"""
    try:
        db = get_database()
        conversation = await db.conversations.find_one({"_id": ObjectId(conversation_id)})
        
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found"
            )
        
        # Get messages
        cursor = db.messages.find({"conversation_id": conversation_id}).sort("created_at", 1)
        messages = await cursor.to_list(length=None)
        
        from app.models.chat import ChatMessage, MessageRole, MessageType
        formatted_messages = [
            ChatMessage(
                role=MessageRole(msg["role"]),
                content=msg["content"],
                message_type=MessageType(msg.get("message_type", "text")),
                metadata=msg.get("metadata"),
                timestamp=msg.get("created_at", msg.get("timestamp"))
            )
            for msg in messages
        ]
        
        return ConversationHistory(
            conversation_id=conversation_id,
            messages=formatted_messages,
            created_at=conversation["created_at"],
            updated_at=conversation["updated_at"],
        )
        
    except Exception as e:
        if isinstance(e, HTTPException):
            raise
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting conversation: {str(e)}"
        )


@router.delete("/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_conversation(
    conversation_id: str,
    current_user: Optional[User] = Depends(get_optional_user),
):
    """Delete a conversation"""
    try:
        db = get_database()
        
        # Check if conversation exists
        conversation = await db.conversations.find_one({"_id": ObjectId(conversation_id)})
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found"
            )
        
        # Delete messages
        await db.messages.delete_many({"conversation_id": conversation_id})
        
        # Delete conversation
        await db.conversations.delete_one({"_id": ObjectId(conversation_id)})
        
        return None
        
    except Exception as e:
        if isinstance(e, HTTPException):
            raise
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting conversation: {str(e)}"
        )

