from bot.risk_levels.base import RiskLevel

class RiskHigh(RiskLevel):
    def name(self):
        return "HIGH"

    def should_alert(self):
        return True

    def action(self):
        return "Notify moderator"
