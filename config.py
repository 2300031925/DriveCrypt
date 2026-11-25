PROJECT_NAME = "DriveCrypt"
TOTAL_VEHICLES = 5
MESSAGE_INTERVAL = 1.0

CRYPTO_SUITES = ["AES-256-GCM", "ChaCha20-Poly1305"]

SELECTION_WEIGHTS = {
    "security": 0.30,
    "latency": 0.25,
    "cpu_efficiency": 0.20,
    "payload_efficiency": 0.15,
    "threat_suitability": 0.10,
}

SWITCH_THRESHOLD = 0.10
DATABASE_PATH = "database/drivecrypt.db"
