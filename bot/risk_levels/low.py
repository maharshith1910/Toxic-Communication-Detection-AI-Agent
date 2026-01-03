from bot.risk_levels.base import RiskLevel

class RiskLow(RiskLevel):
    def name(self):
        return "LOW"

    def should_alert(self):
        return False

    def action(self):
        return "Log only"
