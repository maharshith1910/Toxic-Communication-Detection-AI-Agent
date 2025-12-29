from bot.bot_core import ToxicityAgent
from bot.intervention_engine import intervention
from bot.response_templates import generate_response

class RootAgent:
    def __init__(self):
        self.agent = ToxicityAgent()

    def process_message(self, sender, receiver, text):
        self.agent.observe(sender, receiver, text)

    def finalize_decision(self):
        risk, history = self.agent.assess()
        action = intervention(risk)
        response = generate_response(risk, history)

        return {
            "risk_level": risk,
            "action": action,
            "details": response
        }
