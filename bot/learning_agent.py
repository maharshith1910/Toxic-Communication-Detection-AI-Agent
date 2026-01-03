from datetime import datetime
from bot.dataset_manager import append_sample

class LearningAgent:
    def should_learn(self, risk_level: str):
        # Learn only from medium+ risk
        return risk_level in {"MEDIUM", "HIGH", "CRITICAL"}

    def record(self, text, prediction, risk, llm_hint):
        sample = {
            "timestamp": datetime.utcnow().isoformat(),
            "text": text,
            "predicted_label": prediction,
            "risk_level": risk.name(),
            "risk_score": round(risk.score, 2),
            "llm_hint": llm_hint,
            "source": "online"
        }

        append_sample(sample)
