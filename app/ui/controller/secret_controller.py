from ui.read_input import InputUI
from security.encryptor import Encryptor
from repository.secret_repository import SecretRepository
from pprint import pprint
from security.encrypted_message import EncryptedMessage

class SecretController:
    def encrypt_secret_action(self):
        """
        Encrypt a secret using the provided password.
        
        :param password: The password to use for encryption.
        :param name: The name of the secret.
        :param message: The message to encrypt.
        """

        name = InputUI().ask("Enter the name of the secret: ")
        password = InputUI().get_password("Enter encryption password: ")
        message = InputUI().input_message() # can be message or file content

        encrypted = Encryptor().encrypt(password, message)
        secretRepository = SecretRepository()
        secretRepository.add_secret(name, encrypted)

    def decrypt_secret_action(self, name: str, password: str) -> str:
        """
        Decrypt a secret using the provided password.
        
        :param name: The name of the secret.
        :param password: The password to use for decryption.
        :return: The decrypted message as a string.
        :raises ValueError: If decryption fails due to incorrect password or corrupted file.
        """

        encryptor = Encryptor()
        secretRepository = SecretRepository()
        secret_record = secretRepository.get_secret_by_name(name)
        message = EncryptedMessage.from_secret_record(secret_record)
        decrypted_bytes = encryptor.decrypt(password, message)
        print(decrypted_bytes.decode())
        return decrypted_bytes.decode()