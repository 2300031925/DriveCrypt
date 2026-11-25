import random
import time
import uuid

MESSAGE_TYPES = [
    "speed", "gps", "emergency", "sensor", "authentication"
]


def generate_message(vehicle_id):
    message_type = random.choice(MESSAGE_TYPES)

    payloads = {
        "speed": {"speed_kmph": round(random.uniform(0, 120), 2)},
        "gps": {
            "latitude": round(random.uniform(12.0, 18.0), 6),
            "longitude": round(random.uniform(77.0, 84.0), 6)
        },
        "emergency": {"emergency_level": random.choice([1, 2, 3])},
        "sensor": {"obstacle_distance": round(random.uniform(1, 100), 2)},
        "authentication": {"status": "vehicle_auth_request"}
    }

    return {
        "message_id": str(uuid.uuid4()),
        "vehicle_id": vehicle_id,
        "message_type": message_type,
        "payload": payloads[message_type],
        "timestamp": time.time(),
        "sequence_number": random.randint(1, 100000)
    }


if __name__ == "__main__":
    print(generate_message("AV-01"))
