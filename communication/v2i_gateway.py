import json

from security.encryption import CryptoEngine
from security.key_manager import KeyManager


class V2IGateway:
    def __init__(self, key_manager=None):
        self.key_manager = key_manager or KeyManager()
        self.message_issues = []
        self.engine = CryptoEngine()
        self.allowed_algorithms = {"AES-256-GCM", "ChaCha20-Poly1305"}

    def _encrypt_message(self, vehicle_id, direction, payload, algorithm):
        if algorithm not in self.allowed_algorithms:
            raise ValueError("Unapproved cryptographic algorithm")
        key = self.key_manager.get_key(vehicle_id)
        key_version = self.key_manager.key_versions[vehicle_id]
        metadata = {
            "vehicle_id": vehicle_id,
            "direction": direction,
            "algorithm": algorithm,
            "key_version": key_version,
        }
        aad = json.dumps(metadata, sort_keys=True).encode("utf-8")
        plaintext = json.dumps(payload, sort_keys=True).encode("utf-8")
        encrypted = self.engine.encrypt(plaintext, key, algorithm, aad)
        envelope = {**metadata, "encrypted_data": encrypted}
        self.message_issues.append(envelope)
        return envelope

    def vehicle_to_central(self, message, algorithm="ChaCha20-Poly1305"):
        if not isinstance(message, dict) or "vehicle_id" not in message:
            raise ValueError("Message must contain a registered vehicle_id")
        return self._encrypt_message(
            message["vehicle_id"], "uplink", message, algorithm
        )

    def central_to_vehicle(self, vehicle_id, payload, algorithm="ChaCha20-Poly1305"):
        return self._encrypt_message(vehicle_id, "downlink", payload, algorithm)

    def receive(self, envelope):
        vehicle_id = envelope["vehicle_id"]
        if envelope["algorithm"] not in self.allowed_algorithms:
            raise ValueError("Unapproved cryptographic algorithm")
        current_version = self.key_manager.key_versions.get(vehicle_id)
        if current_version != envelope["key_version"]:
            raise ValueError("Invalid or outdated key version")
        metadata = {
            "vehicle_id": vehicle_id,
            "direction": envelope["direction"],
            "algorithm": envelope["algorithm"],
            "key_version": envelope["key_version"],
        }
        aad = json.dumps(metadata, sort_keys=True).encode("utf-8")
        key = self.key_manager.get_key(vehicle_id)
        plaintext = self.engine.decrypt(envelope["encrypted_data"], key, aad)
        return json.loads(plaintext.decode("utf-8"))
