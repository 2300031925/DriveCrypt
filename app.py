import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from vehicles.simulator import VehicleSimulator
from intelligence.classifier import classify_message
from intelligence.weighted_selector import WeightedCryptoSelector
from intelligence.switching import CryptoSwitcher
from security.key_manager import KeyManager
from security.encryption import CryptoEngine
from security.receiver import SecureReceiver
from database.storage import DatabaseStorage


class DriveCryptApp:
    def __init__(self, total_vehicles=5):
        self.simulator = VehicleSimulator(total_vehicles)
        self.selector = WeightedCryptoSelector()
        self.switcher = CryptoSwitcher()
        self.keys = KeyManager()
        self.receiver = SecureReceiver(self.keys)
        self.database = DatabaseStorage()
        for vehicle_id in self.simulator.vehicle_ids:
            self.keys.register_vehicle(vehicle_id)

    def process_message(self, message, threat_level="LOW", hardware_profile="BALANCED"):
        item = classify_message(message)
        decision = self.selector.select_algorithm(
            item, threat_level=threat_level, hardware_profile=hardware_profile
        )
        switch = self.switcher.choose(item["vehicle_id"], decision)
        algorithm = switch["algorithm"]
        key = self.keys.get_key(item["vehicle_id"])
        aad = json.dumps({
            "vehicle_id": item["vehicle_id"],
            "message_id": item["message_id"],
            "algorithm": algorithm
        }, sort_keys=True).encode("utf-8")
        plaintext = json.dumps(item, sort_keys=True).encode("utf-8")
        encrypted = CryptoEngine.encrypt(plaintext, key, algorithm, aad)
        recovered = self.receiver.receive(item["vehicle_id"], encrypted, aad)
        result = {
            "status": "ACCEPTED",
            "vehicle_id": item["vehicle_id"],
            "message_type": item["message_type"],
            "priority": item["priority"],
            "threat_level": threat_level,
            "hardware_profile": hardware_profile,
            "algorithm": algorithm,
            "weighted_scores": decision["scores"],
            "switch": switch,
            "decrypted_message": json.loads(recovered.decode("utf-8"))
        }
        self.database.save_message({
            **item, "algorithm": algorithm, "direction": "uplink",
            "threat_level": threat_level
        })
        return result

    def run(self, cycles=2):
        for cycle in range(cycles):
            threat_level = "LOW" if cycle == 0 else "HIGH"
            print(f"\n=== DriveCrypt cycle {cycle + 1} | Threat: {threat_level} ===")
            messages = self.simulator.generate_messages()
            with ThreadPoolExecutor(max_workers=min(len(messages), 10)) as executor:
                futures = [executor.submit(self.process_message, message, threat_level) for message in messages]
                for future in as_completed(futures):
                    result = future.result()
                    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    DriveCryptApp(total_vehicles=5).run(cycles=2)
