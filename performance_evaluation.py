import json
import time
import psutil
from security.key_manager import KeyManager
from security.encryption import CryptoEngine
from intelligence.weighted_selector import WeightedCryptoSelector
from intelligence.switching import CryptoSwitcher


def run_benchmark(iterations=1000):
    vehicle_id = "AV-01"
    keys = KeyManager()
    keys.register_vehicle(vehicle_id)
    key = keys.get_key(vehicle_id)
    selector = WeightedCryptoSelector()
    switcher = CryptoSwitcher()
    payload = json.dumps({
        "vehicle_id": vehicle_id,
        "message_type": "sensor",
        "priority": "HIGH",
        "payload": {"obstacle_distance": 24.5}
    }, sort_keys=True).encode("utf-8")
    aad = json.dumps({"vehicle_id": vehicle_id, "algorithm": "ChaCha20-Poly1305"}, sort_keys=True).encode("utf-8")
    process = psutil.Process()
    memory_before = process.memory_info().rss / (1024 * 1024)
    process.cpu_percent(interval=None)
    start = time.perf_counter()
    for _ in range(iterations):
        encrypted = CryptoEngine.encrypt(payload, key, "ChaCha20-Poly1305", aad)
        decrypted = CryptoEngine.decrypt(encrypted, key, aad)
        if decrypted != payload:
            raise RuntimeError("Decryption validation failed")
    crypto_seconds = time.perf_counter() - start
    cpu_percent = process.cpu_percent(interval=None)
    memory_after = process.memory_info().rss / (1024 * 1024)

    start = time.perf_counter()
    for index in range(iterations):
        threat = "LOW" if index % 2 == 0 else "HIGH"
        decision = selector.select_algorithm(
            {"message_type": "speed", "priority": "MEDIUM"},
            threat_level=threat
        )
        switcher.choose(vehicle_id, decision)
    switching_seconds = time.perf_counter() - start

    print("\n=== DriveCrypt Performance Evaluation ===")
    print(f"Iterations: {iterations}")
    print(f"Encryption + decryption average: {(crypto_seconds / iterations) * 1000:.4f} ms/message")
    print(f"Round-trip throughput: {iterations / crypto_seconds:.2f} messages/second")
    print(f"CPU usage during benchmark: {cpu_percent:.2f}%")
    print(f"Memory before: {memory_before:.2f} MB")
    print(f"Memory after: {memory_after:.2f} MB")
    print(f"Weighted selection + switching average: {(switching_seconds / iterations) * 1000:.4f} ms/decision")
    print("Decryption integrity: PASSED")


if __name__ == "__main__":
    run_benchmark()
