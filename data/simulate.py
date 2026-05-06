import random
import numpy as np
import pandas as pd

ATTACK_TYPES = ["normal", "port_scan", "brute_force", "ddos", "malware", "phishing"]
SUSPICIOUS_KEYWORDS = [
    "failed login", "unauthorized", "malware", "exploit", "injection",
    "ransomware", "suspicious", "phishing", "trojan", "shellcode",
]
NORMAL_KEYWORDS = [
    "user logged in", "file accessed", "request ok", "session started",
    "heartbeat", "sync complete", "upload finished",
]


def _row(label):
    if label == 0:
        return {
            "packet_size": np.random.normal(500, 120),
            "duration_ms": np.random.normal(200, 60),
            "failed_logins": np.random.poisson(0.2),
            "requests_per_min": np.random.normal(40, 10),
            "unique_ports": np.random.poisson(2),
            "bytes_out": np.random.normal(5000, 1500),
            "bytes_in": np.random.normal(7000, 1800),
            "is_off_hours": int(random.random() < 0.1),
            "label": 0,
        }
    return {
        "packet_size": np.random.normal(1400, 400),
        "duration_ms": np.random.normal(900, 300),
        "failed_logins": np.random.poisson(6),
        "requests_per_min": np.random.normal(220, 80),
        "unique_ports": np.random.poisson(15),
        "bytes_out": np.random.normal(45000, 15000),
        "bytes_in": np.random.normal(2000, 900),
        "is_off_hours": int(random.random() < 0.7),
        "label": 1,
    }


def generate_dataset(n_normal=2000, n_attack=600, seed=42):
    random.seed(seed)
    np.random.seed(seed)
    rows = [_row(0) for _ in range(n_normal)] + [_row(1) for _ in range(n_attack)]
    random.shuffle(rows)
    df = pd.DataFrame(rows)
    for col in ["packet_size", "duration_ms", "requests_per_min", "bytes_out", "bytes_in"]:
        df[col] = df[col].clip(lower=0)
    return df


def generate_event():
    is_attack = random.random() < 0.25
    base = _row(1 if is_attack else 0)
    label = base.pop("label")
    attack_type = random.choice(ATTACK_TYPES[1:]) if is_attack else "normal"
    if is_attack:
        msg = f"{random.choice(SUSPICIOUS_KEYWORDS)} from {_random_ip()} ({attack_type})"
    else:
        msg = f"{random.choice(NORMAL_KEYWORDS)} from {_random_ip()}"
    base.update({
        "src_ip": _random_ip(),
        "dst_ip": _random_ip(),
        "user": random.choice(["alice", "bob", "carol", "dan", "eve", "svc-bot"]),
        "log_message": msg,
        "true_label": label,
        "attack_type": attack_type,
    })
    return base


def _random_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))


FEATURE_COLUMNS = [
    "packet_size", "duration_ms", "failed_logins", "requests_per_min",
    "unique_ports", "bytes_out", "bytes_in", "is_off_hours",
]
