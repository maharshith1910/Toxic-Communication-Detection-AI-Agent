from fastapi import APIRouter
from api.schemas import MessageRequest
from bot.agent import RootAgent

router = APIRouter()
agent = RootAgent()

@router.post("/analyze")
def analyze(data: MessageRequest):
    return agent.analyze(data.text)
