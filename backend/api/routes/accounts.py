from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel, Field

from backend.accounts import accounts
from backend.rag.services.chat_service import ChatService
from backend.rag.services.knowledge_service import KnowledgeService

router = APIRouter(tags=["Accounts"])
chat = ChatService()
knowledge = KnowledgeService()


class RegisterIn(BaseModel):
    email: str
    password: str = Field(min_length=8, max_length=80)
    plan: str


class LoginIn(BaseModel):
    email: str
    password: str


class OtpRequestIn(BaseModel):
    phone: str


class OtpVerifyIn(BaseModel):
    phone: str
    code: str = Field(min_length=5, max_length=5)
    plan: str = "window"


class AssistantIn(BaseModel):
    id: str = ""
    name: str = Field(min_length=1, max_length=120)
    trade: str = ""
    city: str = ""
    tone: str = ""
    offerings: str = ""
    hours: str = ""


class PublicChatIn(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


def _user(authorization: str | None):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="ورود لازم است.")
    user = accounts.by_token(authorization.removeprefix("Bearer ").strip())
    if not user:
        raise HTTPException(status_code=401, detail="نشست معتبر نیست.")
    return user


@router.post("/auth/register")
def register(payload: RegisterIn):
    try:
        return accounts.register(payload.email, payload.password, payload.plan)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/auth/otp/request")
def request_otp(payload: OtpRequestIn):
    try:
        code = accounts.request_otp(payload.phone)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    body = {"sent": code is None}
    if code:
        body["dev_code"] = code
    return body


@router.post("/auth/otp/verify")
def verify_otp(payload: OtpVerifyIn):
    try:
        return accounts.verify_otp(payload.phone, payload.code, payload.plan)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/auth/login")
def login(payload: LoginIn):
    try:
        return accounts.login(payload.email, payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/me")
def me(authorization: str | None = Header(default=None)):
    return accounts.public_user(_user(authorization))


@router.post("/me/assistants")
def create_assistant(payload: AssistantIn, authorization: str | None = Header(default=None)):
    user = _user(authorization)
    try:
        assistant = accounts.add_assistant(user, payload.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    knowledge.add_profile(assistant["id"], payload.model_dump())
    return assistant


@router.get("/public/{slug}")
def public_profile(slug: str):
    found = accounts.by_slug(slug)
    if not found:
        raise HTTPException(status_code=404, detail="دستیار پیدا نشد.")
    user, assistant = found
    return {
        "name": assistant["name"],
        "trade": assistant["trade"],
        "city": assistant["city"],
        "badge": accounts.public_user(user)["limits"]["badge"],
    }


@router.post("/public/{slug}/chat")
def public_chat(slug: str, payload: PublicChatIn):
    found = accounts.by_slug(slug)
    if not found:
        raise HTTPException(status_code=404, detail="دستیار پیدا نشد.")
    user, assistant = found
    try:
        accounts.consume_chat(user)
    except ValueError as exc:
        raise HTTPException(status_code=402, detail=str(exc)) from exc
    result = chat.send_message(payload.question, assistant["id"], assistant.get("tone") or "محترمانه")
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("message", "chat failed"))
    return {
        "answer": result["answer"],
        "sources": result.get("sources", []),
        "abstained": result.get("abstained", False),
    }
