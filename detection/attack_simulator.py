import copy
import time

class AttackSimulator:
    def tamper(self, message):
        attacked = copy.deepcopy(message)
        attacked["payload"] = {"tampered": True}
        attacked["attack"] = "tampering"
        return attacked

    def replay(self, message):
        attacked = copy.deepcopy(message)
        attacked["attack"] = "replay"
        return attacked

    def impersonate(self, message):
        attacked = copy.deepcopy(message)
        attacked["vehicle_id"] = "AV-FAKE"
        attacked["attack"] = "impersonation"
        return attacked

    def downgrade(self, message):
        attacked = copy.deepcopy(message)
        attacked["requested_algorithm"] = "UNAPPROVED-LEGACY"
        attacked["attack"] = "downgrade"
        return attacked

if __name__ == "__main__":
    simulator = AttackSimulator()
    sample = {"vehicle_id": "AV-01", "payload": {"speed_kmph": 60}, "timestamp": time.time()}
    print("Tampering:", simulator.tamper(sample))
    print("Replay:", simulator.replay(sample))
    print("Impersonation:", simulator.impersonate(sample))
    print("Downgrade:", simulator.downgrade(sample))
