from security.encryption import CryptoEngine
from security.key_manager import KeyManager

class SecureReceiver:
    def __init__(self, key_manager):
        self.key_manager = key_manager
        self.engine = CryptoEngine()

    def receive(self, vehicle_id, encrypted_data, aad=None):
        key = self.key_manager.get_key(vehicle_id)
        return self.engine.decrypt(encrypted_data, key, aad)

if __name__ == "__main__":
    manager = KeyManager()
    manager.register_vehicle("AV-01")
    message = b"DriveCrypt test"
    key = manager.get_key("AV-01")
    encrypted = CryptoEngine.encrypt(message, key, "AES-256-GCM")
    receiver = SecureReceiver(manager)
    print("Received:", receiver.receive("AV-01", encrypted).decode("utf-8"))
