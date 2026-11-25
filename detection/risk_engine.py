class RiskEngine:
    RISK_WEIGHTS = {
        "tampering": 0.35,
        "replay": 0.25,
        "impersonation": 0.25,
        "downgrade": 0.15,
    }

    def assess(self, detection_result):
        alerts = detection_result.get("alerts", [])
        risk_score = 0.0

        for alert in alerts:
            if "TAMPERING" in alert:
                risk_score += self.RISK_WEIGHTS["tampering"]
            elif "REPLAY" in alert:
                risk_score += self.RISK_WEIGHTS["replay"]
            elif "IMPERSONATION" in alert:
                risk_score += self.RISK_WEIGHTS["impersonation"]
            elif "DOWNGRADE" in alert:
                risk_score += self.RISK_WEIGHTS["downgrade"]

        risk_score = min(risk_score, 1.0)
        if risk_score >= 0.70:
            level = "CRITICAL"
        elif risk_score >= 0.35:
            level = "HIGH"
        elif risk_score > 0:
            level = "MEDIUM"
        else:
            level = "LOW"
 
        return {
            "risk_score": round(risk_score, 2),
            "risk_level": level,
            "alerts": alerts,
            "recommended_action": "REJECT_AND_ISOLATE" if level in ("HIGH", "CRITICAL") else "MONITOR"
        }


if __name__ == "__main__":
    engine = RiskEngine()
    sample = {"detected": True, "alerts": ["MESSAGE_TAMPERING", "REPLAY_ATTACK"]}
    print(engine.assess(sample))
