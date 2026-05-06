import os
import joblib
import numpy as np

MODEL_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models")


class DetectionAgent:
    """Ensembles a Random Forest classifier and an Isolation Forest anomaly detector."""

    name = "detection"

    def __init__(self):
        self.rf = joblib.load(os.path.join(MODEL_DIR, "random_forest.joblib"))
        self.iso = joblib.load(os.path.join(MODEL_DIR, "isolation_forest.joblib"))
        self.features = joblib.load(os.path.join(MODEL_DIR, "feature_columns.joblib"))

    def analyze(self, event):
        x = np.array([[event[f] for f in self.features]])
        rf_proba = float(self.rf.predict_proba(x)[0, 1])
        iso_score = float(-self.iso.score_samples(x)[0])
        iso_norm = float(np.clip((iso_score - 0.4) / 0.4, 0, 1))
        ensemble = 0.65 * rf_proba + 0.35 * iso_norm
        return {
            "rf_proba": round(rf_proba, 3),
            "anomaly_score": round(iso_norm, 3),
            "ensemble": round(ensemble, 3),
        }
