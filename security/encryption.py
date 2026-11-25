import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

class CryptoEngine:
    @staticmethod
    def encrypt(plaintext, key, algorithm, aad=None):
        if len(key) != 32: raise ValueError("Key must contain 32 bytes")
        nonce = os.urandom(12)
        cipher = AESGCM(key) if algorithm == "AES-256-GCM" else ChaCha20Poly1305(key) if algorithm == "ChaCha20-Poly1305" else None
        if cipher is None: raise ValueError("Unsupported algorithm")
        ciphertext = cipher.encrypt(nonce, plaintext, aad)
        return {"algorithm": algorithm, "nonce": base64.b64encode(nonce).decode(), "ciphertext": base64.b64encode(ciphertext).decode()}

    @staticmethod
    def decrypt(data, key, aad=None):
        nonce = base64.b64decode(data["nonce"])
        ciphertext = base64.b64decode(data["ciphertext"])
        algorithm = data["algorithm"]
        cipher = AESGCM(key) if algorithm == "AES-256-GCM" else ChaCha20Poly1305(key) if algorithm == "ChaCha20-Poly1305" else None
        if cipher is None: raise ValueError("Unsupported algorithm")
        return cipher.decrypt(nonce, ciphertext, aad)

if __name__ == "__main__":
    key = AESGCM.generate_key(bit_length=256)
    message = b"DriveCrypt secure message"
    for algorithm in ["AES-256-GCM", "ChaCha20-Poly1305"]:
        encrypted = CryptoEngine.encrypt(message, key, algorithm)
        print(algorithm, CryptoEngine.decrypt(encrypted, key).decode())
