from db.connection import Connection
from security.encrypted_message import EncryptedMessage

class SecretRepository:
    def __init__(self):
        self.connection = Connection().get_connection()

    def get_secrets(self):
        cursor = self.connection.execute('SELECT * FROM secret')
        return cursor.fetchall()
    def get_secret_by_name(self, name: str):
        cursor = self.connection.execute(
            'SELECT * FROM secret WHERE name = ?',
            (name,)
        )
        return cursor.fetchone()
    def add_secret(self, name: str, message: EncryptedMessage, type: str = "message"):
        self.connection.execute(
            'INSERT INTO secret (name, value, type, hash_salt, hash_nonce, hash_tag) VALUES (?, ?, ?, ?, ?, ?)',
            (name, message.get_message(), type, message.get_salt(), message.get_nonce(), message.get_tag())
        )
        self.connection.commit()
    def delete_secret(self, secret_id: int):
        self.connection.execute(
            'DELETE FROM secret WHERE id = ?',
            (secret_id,)
        )
        self.connection.commit()
    def update_secret(self, secret_id: int, name: str, message: EncryptedMessage, type: str):
        self.connection.execute(
            'UPDATE secret SET name = ?, value = ?, hash_salt = ?, hash_nonce = ?, hash_tag = ? WHERE id = ?',
            (name, message.get_message(), message.get_salt(), message.get_nonce(), message.get_tag(), secret_id)
        )
        self.connection.commit()