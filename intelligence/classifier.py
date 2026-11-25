PRIORITY_LEVELS = {
    "emergency": "CRITICAL",
    "authentication": "HIGH",
    "sensor": "HIGH",
    "gps": "MEDIUM",
    "speed": "MEDIUM"
}


def classify_message(message):
    message_type = message.get("message_type", "unknown")

    return {
        "vehicle_id": message.get("vehicle_id"),
        "message_id": message.get("message_id"),
        "message_type": message_type,
        "priority": PRIORITY_LEVELS.get(message_type, "LOW"),
        "payload": message.get("payload", {}),
        "timestamp": message.get("timestamp"),
        "sequence_number": message.get("sequence_number")
    }


if __name__ == "__main__":
    sample = {
        "vehicle_id": "AV-01",
        "message_id": "MSG-001",
        "message_type": "emergency",
        "payload": {"emergency_level": 3},
        "sequence_number": 1
    }
    print(classify_message(sample))
