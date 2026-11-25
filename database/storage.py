import sqlite3
import json
from pathlib import Path

class DatabaseStorage:
    def __init__(self, db_path="database/drivecrypt.db"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.db_path = db_path
        self.initialize()

    def connect(self):
        conn = sqlite3.connect(self.db_path, timeout=30);conn.execute("PRAGMA busy_timeout=30000");return conn

    def initialize(self):
        with self.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    vehicle_id TEXT,
                    message_id TEXT,
                    message_type TEXT,
                    algorithm TEXT,
                    direction TEXT,
                    timestamp REAL,
                    details TEXT
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS security_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    vehicle_id TEXT,
                    event_type TEXT,
                    risk_score REAL,
                    risk_level TEXT,
                    timestamp REAL,
                    details TEXT
                )
            """)

    def save_message(self, message):
        with self.connect() as conn:
            conn.execute(
                "INSERT INTO messages (vehicle_id, message_id, message_type, algorithm, direction, timestamp, details) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (message.get("vehicle_id"), message.get("message_id"),
                 message.get("message_type"), message.get("algorithm"),
                 message.get("direction"), message.get("timestamp"),
                 json.dumps(message))
            )

    def save_security_event(self, event):
        with self.connect() as conn:
            conn.execute(
                "INSERT INTO security_events (vehicle_id, event_type, risk_score, risk_level, timestamp, details) VALUES (?, ?, ?, ?, ?, ?)",
                (event.get("vehicle_id"), event.get("event_type"),
                 event.get("risk_score"), event.get("risk_level"),
                 event.get("timestamp"), json.dumps(event))
            )

if __name__ == "__main__":
    storage = DatabaseStorage()
    storage.save_message({
        "vehicle_id": "AV-01",
        "message_id": "TEST-001",
        "message_type": "speed",
        "algorithm": "AES-256-GCM",
        "direction": "uplink",
        "timestamp": 0
    })
    print("Database initialized and test message saved.")
