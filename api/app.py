from fastapi import FastAPI
from pydantic import BaseModel
from bot.agent import ToxicityAgent

app = FastAPI()
agent = ToxicityAgent()

class Conversation(BaseModel):
    conversation_id: str
    source: str
    text: str

@app.post("/analyze")
def analyze_conversation(data: Conversation):
    result = agent.analyze_conversation(data.text)
    return {
        "conversation_id": data.conversation_id,
        "source": data.source,
        "analysis": result
    }
