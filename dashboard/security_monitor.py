import copy
import pandas as pd

from vehicles.message_generator import generate_message
from detection.attack_simulator import AttackSimulator
from detection.intrusion_detector import IntrusionDetector
from detection.risk_engine import RiskEngine


def run_security_checks():
    """Run controlled synthetic attack scenarios against one generated message."""
    attacker = AttackSimulator()
    detector = IntrusionDetector()
    risk_engine = RiskEngine()
    original = generate_message("AV-01")

    scenarios = [
        ("Tampering", "tamper"),
        ("Replay", "replay"),
        ("Impersonation", "impersonate"),
        ("Downgrade", "downgrade"),
    ]

    records = []
    for label, method_name in scenarios:
        candidate = copy.deepcopy(original)
        attack_method = getattr(attacker, method_name)
        modified = attack_method(candidate)
        if modified is not None:
            candidate = modified

        detection = detector.detect(candidate)
        risk = risk_engine.assess(detection)

        records.append({
            "Attack": label,
            "Detected": bool(detection.get("detected", False)),
            "Alerts": ", ".join(map(str, detection.get("alerts", []))) or "None",
            "Risk Score": risk.get("risk_score", risk.get("score", 0)),
            "Risk Level": risk.get("risk_level", "UNKNOWN"),
            "Recommended Action": risk.get("recommended_action", "Review"),
        })

    return pd.DataFrame(records)
