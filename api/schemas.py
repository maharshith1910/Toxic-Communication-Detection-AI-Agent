from pydantic import BaseModel

class MessageRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    toxicity: str
    risk_score: float
    alert: bool
