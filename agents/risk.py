class RiskAgent:
    """Aggregates detection + intelligence into a 0–100 risk score."""

    name = "risk"

    def evaluate(self, detection, intel):
        combined = 0.7 * detection["ensemble"] + 0.3 * intel["intel_score"]
        score = round(combined * 100, 1)
        if score >= 70:
            level = "critical"
        elif score >= 45:
            level = "high"
        elif score >= 20:
            level = "medium"
        else:
            level = "low"
        return {"risk_score": score, "risk_level": level}
