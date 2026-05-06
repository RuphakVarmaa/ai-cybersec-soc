import re

THREAT_KEYWORDS = {
    "malware": 0.9, "ransomware": 0.95, "trojan": 0.85, "exploit": 0.8,
    "shellcode": 0.85, "injection": 0.75, "phishing": 0.8,
    "unauthorized": 0.7, "failed login": 0.5, "suspicious": 0.6,
}

SAFE_KEYWORDS = {"heartbeat", "sync complete", "session started"}


class IntelligenceAgent:
    """Lightweight NLP-style threat-intel scoring on log messages."""

    name = "intelligence"

    def score(self, event):
        msg = event.get("log_message", "").lower()
        hits = []
        score = 0.0
        for kw, weight in THREAT_KEYWORDS.items():
            if kw in msg:
                hits.append(kw)
                score = max(score, weight)
        if any(s in msg for s in SAFE_KEYWORDS) and not hits:
            score = 0.05
        if re.search(r"\b(\d{1,3}\.){3}\d{1,3}\b", msg) and hits:
            score = min(1.0, score + 0.05)
        return {"intel_score": round(score, 3), "indicators": hits}
