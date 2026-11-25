from pathlib import Path
import time
import csv
from concurrent.futures import ThreadPoolExecutor
from app import DriveCryptApp

def measure(vehicle_count, concurrent):
    engine = DriveCryptApp(total_vehicles=vehicle_count)
    messages = engine.simulator.generate_messages()
    start = time.perf_counter()
    if concurrent:
        with ThreadPoolExecutor(max_workers=min(vehicle_count, 10)) as pool:
            results = list(pool.map(lambda m: engine.process_message(m, threat_level='LOW'), messages))
    else:
        results = [engine.process_message(m, threat_level='LOW') for m in messages]
    elapsed = time.perf_counter() - start
    if len(results) != vehicle_count or any(r['status'] != 'ACCEPTED' for r in results):
        raise RuntimeError('Message validation failed')
    return elapsed, len(results)

rows = []
print('DriveCrypt Concurrent vs Sequential Benchmark')
for count in [5, 10, 20, 50]:
    for mode, concurrent in [('Sequential', False), ('Concurrent', True)]:
        elapsed, number = measure(count, concurrent)
        throughput = number / elapsed
        rows.append([count, mode, number, round(elapsed, 6), round(throughput, 2), 'PASSED'])
        print(f'{count} vehicles | {mode} | {elapsed:.4f} seconds | {throughput:.2f} msg/sec | PASSED')

with open('concurrent_benchmark.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Vehicles', 'Mode', 'Messages', 'Elapsed_seconds', 'Throughput_msg_sec', 'Status'])
    writer.writerows(rows)
print('Results saved to concurrent_benchmark.csv')
