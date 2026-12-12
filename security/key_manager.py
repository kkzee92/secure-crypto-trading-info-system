"""Secure key management - never store in plaintext."""
import os
from cryptography.fernet import Fernet
import base64

class KeyManager:
    def __init__(self):
        # Load encryption key from env (generate once and store securely)
        key = os.getenv("ENCRYPTION_KEY")
        if not key:
            # Demo only - in production require pre-generated key
            key = Fernet.generate_key().decode()
            print("WARNING: Generated temporary encryption key. Set ENCRYPTION_KEY env var.")
        self.cipher = Fernet(key.encode() if isinstance(key, str) else key)
    
    def encrypt_secret(self, plaintext: str) -> str:
        return self.cipher.encrypt(plaintext.encode()).decode()
    
    def decrypt_secret(self, ciphertext: str) -> str:
        return self.cipher.decrypt(ciphertext.encode()).decode()
    
    def get_api_key(self, exchange: str):
        # Prefer env vars
        env_key = os.getenv(f"{exchange.upper()}_API_KEY")
        if env_key:
            return env_key
        return None  # Never fallback to files
