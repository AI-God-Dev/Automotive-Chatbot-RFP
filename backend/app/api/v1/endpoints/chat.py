"""
Chat endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from app.models.chat import ChatRequest, ChatResponse
from app.services.chatbot_service import ChatbotService
from app.api.dependencies import get_current_user, get_optional_user
from app.models.user import User

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: Optional[User] = Depends(get_optional_user),
):
    """
    Send a message to the chatbot and get a response
    
    - **message**: The user's message
    - **conversation_id**: Optional existing conversation ID
    - **session_id**: Optional session ID
    - **context**: Optional additional context
    """
    try:
        chatbot_service = ChatbotService()
        
        response = await chatbot_service.process_message(
            message=request.message,
            conversation_id=request.conversation_id,
            session_id=request.session_id,
            user_id=str(current_user.id) if current_user else None,
            context=request.context
        )
        
        return ChatResponse(**response)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing chat message: {str(e)}"
        )


@router.get("/suggestions")
async def get_suggestions():
    """Get suggested questions/starters"""
    suggestions = [
        "What vehicles do you recommend for a family?",
        "Compare SUVs under $40,000",
        "What's the difference between hybrid and electric vehicles?",
        "Tell me about vehicle financing options",
        "Schedule a test drive",
        "What vehicles have the best fuel economy?",
        "Help me find a reliable used car",
        "What safety features should I look for?",
    ]
    return {"suggestions": suggestions}

