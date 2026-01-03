from bot.risk_levels.base import RiskLevel

class RiskMedium(RiskLevel):
    def name(self):
        return "MEDIUM"

    def should_alert(self):
        return True

    def action(self):
        return "Warn user"
