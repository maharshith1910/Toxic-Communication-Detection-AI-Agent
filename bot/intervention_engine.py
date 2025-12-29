def intervention(risk):
    if risk == "HIGH":
        return "Immediate human mediation recommended"
    elif risk == "MEDIUM":
        return "Monitor conversation closely"
    return "No action required"
