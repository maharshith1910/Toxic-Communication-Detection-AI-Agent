from src.inference.predict import predict_toxicity
from src.inference.risk_scoring import resolve_risk
from bot.intervention_engine import handle_intervention
from bot.meaning_agent import MeaningAgent

#This will help the ML model to boost the confidence. It comes from Gemini adk. (MeaningAgent)
LLM_RISK_BOOST = {
    "LOW": 0.0,
    "MEDIUM": 0.15,
    "HIGH": 0.35,
    "CRITICAL": 0.6
}

class RootAgent:
    def __init__(self):
        self.meaning_agent = MeaningAgent()
        print("Root Agent created")

    from src.inference.predict import predict_toxicity
from src.inference.risk_scoring import resolve_risk
from bot.intervention_engine import handle_intervention
from bot.meaning_agent import MeaningAgent

#This will help the ML model to boost the confidence. It comes from Gemini adk. (MeaningAgent)
LLM_RISK_BOOST = {
    "LOW": 0.0,
    "MEDIUM": 0.15,
    "HIGH": 0.35,
    "CRITICAL": 0.6
}

class RootAgent:
    def __init__(self):
        self.meaning_agent = MeaningAgent()
        print("Root Agent created")

    def analyze(self, text: str):
    # ML prediction
        label, confidence = predict_toxicity(text)
        confidence = float(confidence)

    # Gemini meaning agent
        try:
            meaning = self.meaning_agent.analyze_meaning(text)
            llm_hint = meaning.get("harassment_risk", "LOW")
        except Exception:
            llm_hint = "LOW"

    # HARD OVERRIDE (THIS FIXES YOUR BUG)
        if llm_hint in ("HIGH", "CRITICAL"):
            label = "toxic"

        if label == "toxic":
            self.history_toxic_count += 1

    #Confidence fusion
        confidence += LLM_RISK_BOOST.get(llm_hint, 0.0)
        confidence = min(confidence, 1.0)

    # Risk resolution (NO history arg)
        risk = resolve_risk(label, confidence)

    #Intervention
        if risk.should_alert():
            handle_intervention(text, risk)

        return {
            "toxicity": label,
            "risk_level": risk.name(),
            "risk_score": round(risk.score, 2),
            "llm_hint": llm_hint,
            "alert": risk.should_alert()
        }
