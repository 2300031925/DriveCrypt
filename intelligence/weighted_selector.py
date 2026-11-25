from config import SELECTION_WEIGHTS


class WeightedCryptoSelector:
    def __init__(self):
        self.weights = SELECTION_WEIGHTS

    def select_algorithm(self, message, threat_level="LOW", hardware_profile="BALANCED"):
        message_type = str(message.get("message_type", "speed")).lower()
        priority = str(message.get("priority", "MEDIUM")).upper()
        threat_level = str(threat_level).upper()
        hardware_profile = str(hardware_profile).upper()

        # Illustrative simulation profiles, not measured hardware benchmarks.
        profiles = {
            "AES-256-GCM": {
                "security": 0.98,
                "latency": 0.84,
                "cpu_efficiency": 0.80,
                "payload_efficiency": 0.85,
                "threat_suitability": 0.98 if threat_level == "HIGH" or priority == "CRITICAL" or message_type in {"emergency", "authentication"} else 0.78,
            },
            "ChaCha20-Poly1305": {
                "security": 0.95,
                "latency": 0.91,
                "cpu_efficiency": 0.95,
                "payload_efficiency": 0.85,
                "threat_suitability": 0.35 if threat_level == "HIGH" or priority == "CRITICAL" or message_type in {"emergency", "authentication"} else 0.82,
            },
        }

        if hardware_profile == "CPU_LIMITED":
            profiles["ChaCha20-Poly1305"]["cpu_efficiency"] = 0.99
            profiles["AES-256-GCM"]["cpu_efficiency"] = 0.65
        elif hardware_profile == "LATENCY_CRITICAL":
            profiles["ChaCha20-Poly1305"]["latency"] = 0.98
            profiles["AES-256-GCM"]["latency"] = 0.72

        scores = {
            algorithm: round(sum(self.weights[key] * metrics[key] for key in self.weights), 4)
            for algorithm, metrics in profiles.items()
        }
        selected = max(scores, key=scores.get)
        return {
            "selected_algorithm": selected,
            "scores": scores,
            "message_type": message_type,
            "priority": priority,
            "threat_level": threat_level,
            "hardware_profile": hardware_profile,
            "reason": "Highest weighted score using security, latency, CPU, payload and threat suitability",
        }
