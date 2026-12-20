from fastapi import APIRouter, HTTPException , Depends
from pydantic import BaseModel, Field

from backend.api.dependencies import (
    get_chat_service,
    get_knowledge_service
)

from backend.rag.services.chat_service import ChatService
from backend.rag.services.knowledge_service import KnowledgeService

router = APIRouter(
    prefix="/businesses",
     tags=["Assistant"])



class ProfileIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    trade: str = ""
    city: str = ""
    tone: str = ""
    offerings: str = ""
    hours: str = ""
    notes: str = ""


class ChatIn(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    tone: str = "محترمانه"


@router.post("/{business_id}/knowledge")
def save_knowledge(
    business_id: str,
    profile: ProfileIn,
    knowledge: KnowledgeService = Depends(get_knowledge_service),
    ):
        if len(business_id) < 8:
             raise HTTPException(
                  status_code=400,
                  detail="invalid bussiness_id"
             )

        return knowledge.add_profile(
             business_id,
             profile.model_dump()
        )

    

@router.post("/{business_id}/chat")
def ask(
    business_id: str,
    payload: ChatIn,
    chat: ChatService = Depends(get_chat_service),
    ):
        result = chat.send_message(payload.question,
                                business_id,
                                payload.tone)
        if not result.get("success"):
            raise HTTPException(status_code=400,
                                detail=result.get("message", "chat failed"))
        return result
