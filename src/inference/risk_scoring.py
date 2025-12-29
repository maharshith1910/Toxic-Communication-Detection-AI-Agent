def compute_risk(scores):
    avg_score = sum(scores) / len(scores)

    if avg_score > 0.65:
        return "HIGH"
    elif avg_score > 0.35:
        return "MEDIUM"
    return "LOW"
