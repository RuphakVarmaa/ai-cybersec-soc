class ResponseAgent:
    """Recommends an action based on the risk level."""

    name = "response"

    PLAYBOOK = {
        "critical": ("BLOCK", "Isolate host, block source IP, page on-call analyst."),
        "high": ("ALERT", "Raise SOC alert, capture packet trace, notify owner."),
        "medium": ("MONITOR", "Increase logging, watch for repeats in next 15 min."),
        "low": ("SAFE", "No action; log for audit trail."),
    }

    def recommend(self, risk):
        action, detail = self.PLAYBOOK[risk["risk_level"]]
        return {"action": action, "detail": detail}
