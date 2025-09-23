from fastapi import APIRouter
from .chat import router as chat_router

# Router que inclui os endpoints de chat
api_router = APIRouter()

# endpoints do chat
api_router.include_router(chat_router, tags=["chat"])