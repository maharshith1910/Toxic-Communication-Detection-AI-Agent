from src.inference.predict import predict_toxicity
from src.inference.risk_scoring import compute_risk

class ToxicityAgent:
    def __init__(self):
        self.history = []

    def observe(self, sender, receiver, text):
        score = predict_toxicity(text)
        self.history.append({
            "sender": sender,
            "receiver": receiver,
            "text": text,
            "toxicity": score
        })

    def assess(self):
        scores = [m["toxicity"] for m in self.history]
        risk = compute_risk(scores)
        return risk, self.history
