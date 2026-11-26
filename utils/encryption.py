import os
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()

class EncryptionManager:
    def __init__(self):
        self.enabled = os.getenv('ENCRYPTION', 'False').lower() == 'true'
        if self.enabled:
            key = os.getenv("ENCRYPTION_KEY")
            if not key:
                raise ValueError("ENCRYPTION_KEY not found in environment variables")
            self.cipher = Fernet(key.encode())
        else:
            self.cipher = None
    
    def encrypt(self, data: str) -> str:
        if not data:
            return data
        if not self.enabled:
            return data
        encrypted = self.cipher.encrypt(data.encode())
        return encrypted.decode()
    
    def decrypt(self, encrypted_data: str) -> str:
        if not encrypted_data:
            return encrypted_data
        if not self.enabled:
            return encrypted_data
        decrypted = self.cipher.decrypt(encrypted_data.encode())
        return decrypted.decode()

encryption_manager = EncryptionManager()
