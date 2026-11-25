class IntrusionDetector:
    def __init__(self):
        self.sequence_records = {}
        self.allowed_vehicles = {"AV-01", "AV-02", "AV-03", "AV-04", "AV-05"}
        self.allowed_algorithms = {"AES-256-GCM", "ChaCha20-Poly1305"}

    def detect(self, message):
        alerts = []
        attack = message.get("attack")
        payload = message.get("payload")
        if not isinstance(payload, dict):
            payload = {}

        if attack == "tampering" or payload.get("tampered"):
            alerts.append("MESSAGE_TAMPERING")
        if attack == "replay":
            alerts.append("REPLAY_ATTACK")

        vehicle = message.get("vehicle_id")
        if vehicle not in self.allowed_vehicles or attack == "impersonation":
            alerts.append("IMPERSONATION")

        requested_algorithm = message.get("requested_algorithm")
        if attack == "downgrade" or (requested_algorithm is not None and requested_algorithm not in self.allowed_algorithms):
            alerts.append("ALGORITHM_DOWNGRADE")

        sequence_number = message.get("sequence_number")
        if vehicle in self.allowed_vehicles and sequence_number is not None:
            previous = self.sequence_records.get(vehicle, -1)
            if sequence_number <= previous:
                alerts.append("REPLAY_OR_OUT_OF_ORDER")
            else:
                self.sequence_records[vehicle] = sequence_number

        return {"detected": bool(alerts), "alerts": alerts}
