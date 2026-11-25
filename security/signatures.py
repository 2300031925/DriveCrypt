from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

class SignatureManager:
    def __init__(self):
        self.private_key = ec.generate_private_key(ec.SECP256R1())
        self.public_key = self.private_key.public_key()

    def sign(self, message):
        return self.private_key.sign(message, ec.ECDSA(hashes.SHA256()))

    @staticmethod
    def verify(public_key, message, signature):
        try:
            public_key.verify(signature, message, ec.ECDSA(hashes.SHA256()))
            return True
        except Exception:
            return False

class SessionKeyExchange:
    @staticmethod
    def generate_key_pair():
        private_key = ec.generate_private_key(ec.SECP256R1())
        return private_key, private_key.public_key()

    @staticmethod
    def derive_shared_key(private_key, peer_public_key):
        shared_secret = private_key.exchange(ec.ECDH(), peer_public_key)
        return HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"DriveCrypt V2I session"
        ).derive(shared_secret)

if __name__ == "__main__":
    sender = SignatureManager()
    message = b"DriveCrypt authentication test"
    signature = sender.sign(message)
    print("Signature verified:", SignatureManager.verify(sender.public_key, message, signature))
    a_private, a_public = SessionKeyExchange.generate_key_pair()
    b_private, b_public = SessionKeyExchange.generate_key_pair()
    a_key = SessionKeyExchange.derive_shared_key(a_private, b_public)
    b_key = SessionKeyExchange.derive_shared_key(b_private, a_public)
    print("ECDH shared keys match:", a_key == b_key)
