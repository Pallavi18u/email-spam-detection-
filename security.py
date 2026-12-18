from cryptography.fernet import Fernet
import os

DEFAULT_KEY = "z8p4E3KJkzV0OQbLw4wQ7Y8PbeWv7H8R4yJj4Cq9KqE0="
KEY = os.getenv("FERNET_KEY", DEFAULT_KEY)

cipher = Fernet(KEY.encode())

def encrypt_password(password):
    return cipher.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password):
    return cipher.decrypt(encrypted_password.encode()).decode()