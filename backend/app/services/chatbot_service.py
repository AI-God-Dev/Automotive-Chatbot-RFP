"""
Chatbot service with AI integration
"""
from typing import List, Dict, Any, Optional
from datetime import datetime
import json
from loguru import logger

from app.core.config import settings
from app.models.chat import ChatMessage, MessageRole, MessageType
from app.services.ai_service import AIService
from app.services.knowledge_base_service import KnowledgeBaseService
from app.core.database import get_database


class ChatbotService:
    """Main chatbot service"""
    
    def __init__(self):
        self.ai_service = AIService()
        self.kb_service = KnowledgeBaseService()
        self.db = get_database()
    
    async def process_message(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        session_id: Optional[str] = None,
        user_id: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Process user message and generate response
        
        Args:
            message: User message
            conversation_id: Existing conversation ID
            session_id: Session ID
            user_id: User ID
            context: Additional context
            
        Returns:
            Response dictionary with message and metadata
        """
        try:
            # Get or create conversation
            conversation = await self._get_or_create_conversation(
                conversation_id, session_id, user_id
            )
            
            # Get conversation history
            history = await self._get_conversation_history(conversation["_id"])
            
            # Search knowledge base for relevant information
            kb_results = await self.kb_service.search(message)
            
            # Prepare context for AI
            ai_context = {
                "user_message": message,
                "conversation_history": self._format_history(history),
                "knowledge_base_results": kb_results,
                "context": context or {},
            }
            
            # Generate AI response
            ai_response = await self.ai_service.generate_response(ai_context)
            
            # Save messages
            user_msg = {
                "conversation_id": str(conversation["_id"]),
                "role": "user",
                "content": message,
                "message_type": "text",
                "created_at": datetime.utcnow(),
            }
            
            assistant_msg = {
                "conversation_id": str(conversation["_id"]),
                "role": "assistant",
                "content": ai_response["message"],
                "message_type": "text",
                "metadata": ai_response.get("metadata", {}),
                "created_at": datetime.utcnow(),
            }
            
            # Insert messages
            await self.db.messages.insert_many([user_msg, assistant_msg])
            
            # Update conversation
            await self.db.conversations.update_one(
                {"_id": conversation["_id"]},
                {
                    "$set": {
                        "updated_at": datetime.utcnow(),
                        "message_count": len(history) + 2,
                    }
                }
            )
            
            # Log analytics
            await self._log_analytics(
                user_id, session_id, conversation["_id"], message, ai_response
            )
            
            return {
                "message": ai_response["message"],
                "conversation_id": str(conversation["_id"]),
                "session_id": conversation["session_id"],
                "metadata": ai_response.get("metadata", {}),
                "suggestions": ai_response.get("suggestions", []),
                "timestamp": datetime.utcnow(),
            }
            
        except Exception as e:
            logger.error(f"Error processing message: {e}")
            raise
    
    async def _get_or_create_conversation(
        self,
        conversation_id: Optional[str],
        session_id: Optional[str],
        user_id: Optional[str]
    ) -> Dict[str, Any]:
        """Get existing conversation or create new one"""
        if conversation_id:
            from bson import ObjectId
            conversation = await self.db.conversations.find_one(
                {"_id": ObjectId(conversation_id)}
            )
            if conversation:
                return conversation
        
        # Create new conversation
        import uuid
        new_session_id = session_id or str(uuid.uuid4())
        
        conversation = {
            "user_id": user_id,
            "session_id": new_session_id,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "message_count": 0,
        }
        
        result = await self.db.conversations.insert_one(conversation)
        conversation["_id"] = result.inserted_id
        
        return conversation
    
    async def _get_conversation_history(
        self, conversation_id: Any, limit: int = None
    ) -> List[Dict[str, Any]]:
        """Get conversation history"""
        limit = limit or settings.MAX_CONVERSATION_HISTORY
        cursor = self.db.messages.find(
            {"conversation_id": str(conversation_id)}
        ).sort("created_at", 1).limit(limit)
        
        messages = await cursor.to_list(length=limit)
        return messages
    
    def _format_history(self, history: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Format conversation history for AI"""
        formatted = []
        for msg in history[-settings.MAX_CONVERSATION_HISTORY:]:
            formatted.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        return formatted
    
    async def _log_analytics(
        self,
        user_id: Optional[str],
        session_id: Optional[str],
        conversation_id: Any,
        user_message: str,
        ai_response: Dict[str, Any]
    ):
        """Log analytics events"""
        from app.core.config import settings
        
        if not settings.ENABLE_ANALYTICS:
            return
        
        event = {
            "event_type": "message_exchanged",
            "user_id": user_id,
            "session_id": session_id,
            "conversation_id": str(conversation_id),
            "user_message_length": len(user_message),
            "assistant_message_length": len(ai_response["message"]),
            "timestamp": datetime.utcnow(),
        }
        
        await self.db.analytics.insert_one(event)

