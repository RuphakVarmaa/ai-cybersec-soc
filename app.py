import os
from collections import deque
from datetime import datetime

from flask import Flask, jsonify, render_template

from agents.monitoring import MonitoringAgent
from agents.detection import DetectionAgent
from agents.intelligence import IntelligenceAgent
from agents.risk import RiskAgent
from agents.response import ResponseAgent

app = Flask(__name__)

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models")
if not os.path.exists(os.path.join(MODEL_DIR, "random_forest.joblib")):
    import train
    train.main()

monitor = MonitoringAgent()
detector = DetectionAgent()
intel = IntelligenceAgent()
risk = RiskAgent()
responder = ResponseAgent()

EVENT_LOG = deque(maxlen=200)
STATS = {"total": 0, "alerts": 0, "blocked": 0}


def process_event():
    event = monitor.collect()
    det = detector.analyze(event)
    intel_out = intel.score(event)
    risk_out = risk.evaluate(det, intel_out)
    action_out = responder.recommend(risk_out)

    record = {
        "ts": datetime.utcnow().isoformat(timespec="seconds") + "Z",
        "src_ip": event["src_ip"],
        "dst_ip": event["dst_ip"],
        "user": event["user"],
        "log_message": event["log_message"],
        "attack_type": event["attack_type"],
        **det,
        **intel_out,
        **risk_out,
        **action_out,
    }
    EVENT_LOG.appendleft(record)
    STATS["total"] += 1
    if action_out["action"] in {"ALERT", "BLOCK"}:
        STATS["alerts"] += 1
    if action_out["action"] == "BLOCK":
        STATS["blocked"] += 1
    return record


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tick")
def api_tick():
    record = process_event()
    return jsonify(record)


@app.route("/api/events")
def api_events():
    return jsonify({"events": list(EVENT_LOG), "stats": STATS})


@app.route("/api/stats")
def api_stats():
    return jsonify(STATS)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
