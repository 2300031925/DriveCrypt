import json
import time
import psutil
from security.key_manager import KeyManager
from security.encryption import CryptoEngine

def benchmark(iterations=10000):
    vehicle_id = "AV-01"
    manager = KeyManager()
    manager.register_vehicle(vehicle_id)
    key = manager.get_key(vehicle_id)
    payload = json.dumps({
        "vehicle_id": vehicle_id,
        "message_type": "sensor",
        "priority": "HIGH",
        "payload": {"obstacle_distance": 24.5}
    }, sort_keys=True).encode("utf-8")

    process = psutil.Process()
    results = []

    for algorithm in ("AES-256-GCM", "ChaCha20-Poly1305"):
        aad = json.dumps(
            {"vehicle_id": vehicle_id, "algorithm": algorithm},
            sort_keys=True
        ).encode("utf-8")

        for _ in range(200):
            encrypted = CryptoEngine.encrypt(payload, key, algorithm, aad)
            CryptoEngine.decrypt(encrypted, key, aad)

        memory_before = process.memory_info().rss / (1024 * 1024)
        cpu_before = time.process_time()
        start = time.perf_counter()

        for _ in range(iterations):
            encrypted = CryptoEngine.encrypt(payload, key, algorithm, aad)
            recovered = CryptoEngine.decrypt(encrypted, key, aad)
            if recovered != payload:
                raise RuntimeError("Decryption validation failed")

        elapsed = time.perf_counter() - start
        cpu_elapsed = time.process_time() - cpu_before
        memory_after = process.memory_info().rss / (1024 * 1024)

        results.append({
            "algorithm": algorithm,
            "latency_ms": elapsed * 1000 / iterations,
            "throughput": iterations / elapsed,
            "cpu_percent": cpu_elapsed / elapsed * 100,
            "memory_before_mb": memory_before,
            "memory_after_mb": memory_after
        })

    print("\n=== DriveCrypt Algorithm Comparison ===")
    print(f"Iterations per algorithm: {iterations}")
    for result in results:
        print(f"\n{result['algorithm']}")
        print(f"Average encrypt + decrypt latency: {result['latency_ms']:.4f} ms/message")
        print(f"Throughput: {result['throughput']:.2f} messages/second")
        print(f"Process CPU utilization estimate: {result['cpu_percent']:.2f}%")
        print(f"Memory before: {result['memory_before_mb']:.2f} MB")
        print(f"Memory after: {result['memory_after_mb']:.2f} MB")

if __name__ == "__main__":
    benchmark()
