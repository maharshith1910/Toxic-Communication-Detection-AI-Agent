from bot.intervention_engine import send_email_alert

class DummyRisk:
    def name(self): return "CRITICAL"
    @property
    def score(self): return 0.95
    def action(self): return "Immediate escalation"

send_email_alert(
    "This is a Microsoft SMTP test",
    DummyRisk()
)
