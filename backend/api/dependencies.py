from functools import lru_cache
from backend.rag.services.chat_service import ChatService
from backend.rag.services.knowledge_service import KnowledgeService

@lru_cache
def get_chat_service() -> ChatService:
    return ChatService()

@lru_cache
def get_knowledge_service() -> KnowledgeService:
    return KnowledgeService()