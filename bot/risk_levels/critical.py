from bot.risk_levels.base import RiskLevel

class RiskCritical(RiskLevel):
    def name(self):
        return "CRITICAL"

    def should_alert(self):
        return True

    def action(self):
        return "Immediate HR escalation"
