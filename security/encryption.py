import os
from cryptography.fernet import Fernet
from config.settings import ENCRYPTION_KEY

key = ENCRYPTION_KEY.encode()
cipher_suite = Fernet(key)

def encrypt(value: str) -> str:
    return cipher_suite.encrypt(value.encode()).decode()

def decrypt(value: str) -> str:
    return cipher_suite.decrypt(value.encode()).decode()