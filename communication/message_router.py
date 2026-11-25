from intelligence.classifier import classify_message
from intelligence.weighted_selector import WeightedCryptoSelector


class MessageRouter:
    def __init__(self):
        self.classifier = classify_message
        self.selector = WeightedCryptoSelector()

    def route(self, message, threat_level="LOW"):
        classified = self.classifier(message)
        decision = self.selector.select_algorithm(classified, threat_level)
        return {
            "vehicle_id": classified["vehicle_id"],
            "message_id": classified["message_id"],
            "priority": classified["priority"],
            "message_type": classified["message_type"],
            "crypto_decision": decision,
            "destination": "central_controller"
        }


if __name__ == "__main__":
    sample = {
        "vehicle_id": "AV-01",
        "message_id": "MSG-001",
        "message_type": "emergency",
        "payload": {"emergency_level": 3},
        "timestamp": 0,
        "sequence_number": 1
    }
    print(MessageRouter().route(sample, "HIGH"))
