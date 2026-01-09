class EncryptedMessage:
    def __init__(self, salt: bytes, nonce: bytes, ciphertext: bytes, tag: bytes):
        self.salt = salt
        self.nonce = nonce
        self.ciphertext = ciphertext
        self.tag = tag
    def get_message(self) -> bytes:
        return self.ciphertext
    def get_salt(self) -> bytes:
        return self.salt
    def get_nonce(self) -> bytes:
        return self.nonce
    def get_tag(self) -> bytes:
        return self.tag
    def from_secret_record(record: dict) -> 'EncryptedMessage':
        print(record)
        return EncryptedMessage(
            salt=record['hash_salt'],
            nonce=record['hash_nonce'],
            ciphertext=record['value'],
            tag=record['hash_tag']
        )