def generate_response(risk, history):
    return {
        "risk_level": risk,
        "messages_analyzed": len(history),
        "reason": "Escalation and repeated negative language detected"
        if risk != "LOW"
        else "Normal communication",
    }
