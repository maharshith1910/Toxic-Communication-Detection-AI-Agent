from bot.risk_levels.low import RiskLow
from bot.risk_levels.medium import RiskMedium
from bot.risk_levels.high import RiskHigh
from bot.risk_levels.critical import RiskCritical


def resolve_risk(label: str, confidence: float):
    confidence = float(confidence)

    if confidence < 0.3:
        return RiskLow(confidence)
    elif confidence < 0.6:
        return RiskMedium(confidence)
    elif confidence < 0.8:
        return RiskHigh(confidence)
    else:
        return RiskCritical(confidence)
