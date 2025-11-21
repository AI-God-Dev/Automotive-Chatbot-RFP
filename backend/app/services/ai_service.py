"""
AI service using OpenAI and LangChain
"""
from typing import Dict, Any, List
from loguru import logger
import openai
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferWindowMemory

from app.core.config import settings


class AIService:
    """AI service for generating chatbot responses"""
    
    def __init__(self):
        if not settings.OPENAI_API_KEY:
            logger.warning("OPENAI_API_KEY not set, AI features will be limited")
            self.llm = None
        else:
            openai.api_key = settings.OPENAI_API_KEY
            self.llm = ChatOpenAI(
                model_name=settings.OPENAI_MODEL,
                temperature=settings.OPENAI_TEMPERATURE,
                openai_api_key=settings.OPENAI_API_KEY,
            )
            self._setup_prompt_template()
    
    def _setup_prompt_template(self):
        """Setup prompt template for automotive chatbot"""
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """You are a professional automotive chatbot assistant. Your role is to help users with:

1. Vehicle Information: Provide detailed information about vehicles including specifications, features, pricing, and comparisons
2. Vehicle Recommendations: Suggest vehicles based on user needs and preferences
3. Automotive Questions: Answer questions about maintenance, repairs, parts, and general automotive topics
4. Customer Support: Assist with dealership inquiries, appointments, and services

Guidelines:
- Be friendly, professional, and knowledgeable
- Provide accurate, up-to-date information
- If you don't know something, admit it and offer to help find the answer
- Use the provided knowledge base information when available
- Keep responses concise but informative
- Ask clarifying questions when needed
- Provide helpful suggestions and recommendations

Current context from knowledge base:
{knowledge_base}

Use this information to enhance your responses."""),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}"),
        ])
    
    async def generate_response(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate AI response
        
        Args:
            context: Context dictionary with user_message, conversation_history, knowledge_base_results
            
        Returns:
            Response dictionary with message and metadata
        """
        try:
            if not self.llm:
                # Fallback response if AI is not configured
                return {
                    "message": "I apologize, but the AI service is currently not configured. Please set your OPENAI_API_KEY in the environment variables.",
                    "metadata": {"fallback": True},
                    "suggestions": []
                }
            
            # Format knowledge base information
            kb_info = self._format_knowledge_base(context.get("knowledge_base_results", []))
            
            # Prepare input
            messages = []
            
            # Add conversation history
            for msg in context.get("conversation_history", []):
                if msg["role"] == "user":
                    messages.append(("human", msg["content"]))
                elif msg["role"] == "assistant":
                    messages.append(("ai", msg["content"]))
            
            # Add current message
            messages.append(("human", context["user_message"]))
            
            # Create prompt
            prompt = self.prompt_template.format_messages(
                knowledge_base=kb_info,
                history=messages[:-1] if len(messages) > 1 else [],
                input=context["user_message"]
            )
            
            # Generate response
            response = await self.llm.ainvoke(prompt)
            
            # Extract response text
            response_text = response.content if hasattr(response, 'content') else str(response)
            
            # Generate suggestions
            suggestions = self._generate_suggestions(context["user_message"])
            
            return {
                "message": response_text,
                "metadata": {
                    "model": settings.OPENAI_MODEL,
                    "tokens_used": getattr(response, 'usage', {}).get('total_tokens', 0) if hasattr(response, 'usage') else 0,
                },
                "suggestions": suggestions
            }
            
        except Exception as e:
            logger.error(f"Error generating AI response: {e}")
            # Return fallback response
            return {
                "message": "I apologize, but I'm having trouble processing your request right now. Could you please try rephrasing your question?",
                "metadata": {"error": str(e)},
                "suggestions": []
            }
    
    def _format_knowledge_base(self, kb_results: List[Dict[str, Any]]) -> str:
        """Format knowledge base results for prompt"""
        if not kb_results:
            return "No specific vehicle information found in knowledge base."
        
        formatted = "Relevant vehicle information:\n"
        for result in kb_results[:5]:  # Limit to top 5 results
            if "make" in result and "model" in result:
                formatted += f"- {result.get('year', '')} {result.get('make', '')} {result.get('model', '')}"
                if result.get("description"):
                    formatted += f": {result['description'][:200]}"
                formatted += "\n"
        
        return formatted
    
    def _generate_suggestions(self, user_message: str) -> List[str]:
        """Generate suggested follow-up questions"""
        suggestions = []
        message_lower = user_message.lower()
        
        if "compare" in message_lower or "difference" in message_lower:
            suggestions = [
                "Compare features",
                "Price comparison",
                "Specifications comparison"
            ]
        elif "recommend" in message_lower or "suggest" in message_lower:
            suggestions = [
                "More recommendations",
                "View similar vehicles",
                "Schedule a test drive"
            ]
        elif "price" in message_lower or "cost" in message_lower:
            suggestions = [
                "Financing options",
                "Trade-in value",
                "Additional features pricing"
            ]
        elif any(word in message_lower for word in ["maintenance", "service", "repair"]):
            suggestions = [
                "Schedule service",
                "Find parts",
                "Service costs"
            ]
        else:
            suggestions = [
                "Search vehicles",
                "Get recommendations",
                "Contact dealership"
            ]
        
        return suggestions[:3]  # Limit to 3 suggestions

