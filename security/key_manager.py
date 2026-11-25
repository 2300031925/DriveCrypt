from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class KeyManager:
    def __init__(self):
        self.vehicle_keys = {}
        self.key_versions = {}

    def register_vehicle(self, vehicle_id):
        key = AESGCM.generate_key(bit_length=256)
        self.vehicle_keys[vehicle_id] = key
        self.key_versions[vehicle_id] = 1
        return {"vehicle_id": vehicle_id, "key_version": 1, "status": "registered"}

    def get_key(self, vehicle_id):
        if vehicle_id not in self.vehicle_keys:
            raise ValueError("Vehicle is not registered")
        return self.vehicle_keys[vehicle_id]

    def rotate_key(self, vehicle_id):
        if vehicle_id not in self.vehicle_keys:
            raise ValueError("Vehicle is not registered")
        self.vehicle_keys[vehicle_id] = AESGCM.generate_key(bit_length=256)
        self.key_versions[vehicle_id] += 1
        return self.key_versions[vehicle_id]


if __name__ == "__main__":
    manager = KeyManager()
    print(manager.register_vehicle("AV-01"))
    print("Key rotation version:", manager.rotate_key("AV-01"))
