from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os
from security.encrypted_message import EncryptedMessage

class Encryptor:
    def encrypt(self, password: str, message: str) -> EncryptedMessage:
        message = message.encode()
        salt = os.urandom(16)

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100_000
        )

        key = kdf.derive(password.encode())

        aesgcm = AESGCM(key)
        nonce = os.urandom(12)
        ciphertext = aesgcm.encrypt(nonce, message, None)

        # split cipher and tag
        ct, tag = ciphertext[:-16], ciphertext[-16:]

        return EncryptedMessage(salt, nonce, ct, tag)

    def decrypt(self, password: str, message: EncryptedMessage) -> bytes:
        # Extraire éléments
        salt = message.salt
        nonce = message.nonce
        tag = message.tag
        ciphertext = message.ciphertext

        # Recalcul de la clé
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100_000
        )
        key = kdf.derive(password.encode())

        # Déchiffrement (AES-GCM vérifie le tag)
        aesgcm = AESGCM(key)
        try:
            plaintext = aesgcm.decrypt(nonce, ciphertext + tag, None)
            return plaintext
        except Exception:
            raise ValueError("Mot de passe incorrect ou fichier corrompu")
