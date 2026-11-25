# DriveCrypt

**An Intelligent Weighted Multi-Strategy Adaptive Cryptographic Orchestration Framework for Secure Multi-Vehicle V2I Communication — A Simulation-Based Feasibility Study**

DriveCrypt is a Python simulation framework for exploring adaptive cryptographic selection and secure Vehicle-to-Infrastructure (V2I) communication across multiple simulated autonomous vehicles.

> **Scope:** This project uses synthetic messages and simulated attack scenarios. It is not connected to real vehicles, roadside infrastructure, or a live network. Results describe this implementation and are not evidence of real-world deployment readiness.

## Features

- Multiple simulated autonomous vehicles and synthetic V2I messages.
- Vehicle-to-central and central-to-vehicle communication workflows.
- Message classification and weighted cryptographic suite selection.
- AES-256-GCM and ChaCha20-Poly1305 authenticated encryption.
- Per-vehicle key registration and key management.
- Dynamic suite switching based on weighted-score improvement.
- Receiver-side decryption and integrity validation.
- Synthetic tampering, replay, impersonation, and downgrade scenarios.
- Intrusion detection and risk assessment.
- Sequential-versus-concurrent processing benchmark.
- Comparison of fixed AES, weighted selection, and weighted selection with dynamic switching.
- SQLite storage, CSV exports, and a Streamlit dashboard.

## Architecture

```text
Simulated Vehicles
       |
       v
Message Generation and Classification
       |
       v
Weighted Cryptographic Selector
       |
       v
Dynamic Crypto Switcher
       |
       v
Per-Vehicle Key Management
       |
       v
Encryption and V2I Gateway
       |
       v
Receiver: Decryption and Integrity Validation
       |
       +------> SQLite Storage
       |
       +------> Streamlit Dashboard

Synthetic Attack Simulator
       |
       v
Intrusion Detection and Risk Assessment
       |
       v
Security Monitoring Dashboard
```

## Cryptographic components

| Component | Purpose |
|---|---|
| AES-256-GCM | Authenticated encryption |
| ChaCha20-Poly1305 | Authenticated encryption |
| ECDSA | Digital signatures / authentication support |
| ECDH | Session-key establishment support |
| HKDF | Key derivation support |

ECDSA is a signature mechanism, not an encryption algorithm. The current strategy comparison focuses on AES-256-GCM and ChaCha20-Poly1305.

## Weighted selection

The selector scores eligible suites using security suitability, latency, CPU efficiency, payload efficiency, and threat suitability. Initial weights are defined in `config.py`. They are experimental simulation settings, not universally optimal weights.

The dynamic switcher changes a vehicle's current suite when the candidate score improves by more than the configured threshold.

## Project structure

```text
project/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── algorithm_comparison.py
├── algorithm_comparison_results.csv
├── concurrent_benchmark.py
├── concurrent_benchmark.csv
├── performance_evaluation.py
├── security_strategy_comparison.py
├── security_strategy_comparison.csv
├── vehicles/
├── intelligence/
├── security/
├── communication/
├── detection/
├── database/
├── dashboard/
└── tests/
```

CSV result files are generated when their corresponding experiments are run.

## Requirements

- Python 3.12 or later recommended
- pip
- Windows, Linux, or macOS
- Packages listed in `requirements.txt`

## Installation (Windows CMD)

Run these commands from the project root:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the simulation

```cmd
python app.py
```

## Run the dashboard

```cmd
python -m streamlit run dashboard/dashboard_app.py
```

## Run experiments

```cmd
python performance_evaluation.py
python algorithm_comparison.py
python concurrent_benchmark.py
python security_strategy_comparison.py
```

The scripts generate CSV results in the project root. The dashboard reads these files when available.

## Dashboard sections

1. Vehicle communication simulation
2. Communication records and algorithm usage
3. Vehicle-wise communication and switching history
4. Synthetic attack detection and risk monitoring
5. AES-256-GCM versus ChaCha20-Poly1305 performance
6. Sequential versus concurrent processing
7. Fixed AES versus weighted selection versus weighted selection with dynamic switching

## Recorded example results

These values are from one recorded local simulation run. They are machine- and run-dependent; regenerate them before using them in a formal report.

### Security strategy experiment

| Strategy | Throughput (messages/sec) | Latency (ms) | Switches |
|---|---:|---:|---:|
| Fixed AES | 8390.39 | 0.1192 | 0 |
| Weighted only | 6325.67 | 0.1581 | 0 |
| Weighted + dynamic switching | 8483.78 | 0.1179 | 22 |

### Sequential versus concurrent experiment

The recorded run showed sequential processing faster than threaded processing for the tested synthetic workload. This is an observation about this implementation and workload, not a general conclusion about concurrency.


## start command

To start the process use command prompt and enter command:-
python -m streamlit run dashboard/dashboard_app.py

## Limitations and security notes

- Synthetic data and simulated attacks only.
- No real vehicle, roadside unit, CAN bus, V2X radio, or live network integration.
- Weighted profiles are illustrative and require calibration using reproducible measurements.
- Benchmark values depend on hardware, software versions, background load, and test configuration.
- This is a research simulation, not a production security system.
- A real deployment would require a formal threat model, protocol review, secure provisioning and storage, certificate and revocation management, key rotation and recovery, replay protection, authenticated suite negotiation, independent security testing, and applicable V2X standards compliance.
- Use a fresh, unique nonce for every encryption operation with a given AEAD key. Never reuse an AEAD nonce with the same key.

## Reproducibility

For research reporting, record Python and dependency versions, operating system and hardware, vehicle count, simulation cycles, benchmark repetitions, selection weights, switching threshold, and the exact CSV outputs used for tables and figures. Repeat benchmarks and report averages and variability rather than relying on a single run.

## License

Add the license and attribution terms required by your institution before public distribution.
