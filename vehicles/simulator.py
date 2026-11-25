import time
from concurrent.futures import ThreadPoolExecutor
from vehicles.message_generator import generate_message

class VehicleSimulator:
    def __init__(self, total_vehicles=5):
        self.vehicle_ids = [f"AV-{i:02d}" for i in range(1, total_vehicles + 1)]

    def generate_messages(self):
        with ThreadPoolExecutor(max_workers=len(self.vehicle_ids)) as executor:
            messages = list(executor.map(generate_message, self.vehicle_ids))
        return messages

    def run(self, cycles=3, delay=1):
        for cycle in range(cycles):
            print(f"\\n--- Simulation Cycle {cycle + 1} ---")
            for message in self.generate_messages():
                print(message)
            time.sleep(delay)

if __name__ == "__main__":
    simulator = VehicleSimulator(total_vehicles=5)
    simulator.run(cycles=3, delay=1)
