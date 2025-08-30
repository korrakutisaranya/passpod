import base64
import os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

backend = default_backend()
salt = b'salt_'  

def generate_key(master_password):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=backend
    )
    return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))

def aes_encrypt(data, key):
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key[:32]), modes.CFB(iv), backend=backend)
    encryptor = cipher.encryptor()
    return iv + encryptor.update(data.encode()) + encryptor.finalize()

def aes_decrypt(data, key):
    iv = data[:16]
    cipher = Cipher(algorithms.AES(key[:32]), modes.CFB(iv), backend=backend)
    decryptor = cipher.decryptor()
    return (decryptor.update(data[16:]) + decryptor.finalize()).decode()

def double_encrypt(password, master_password):
    key1 = generate_key(master_password)
    fernet = Fernet(key1)
    first_encrypted = fernet.encrypt(password.encode())

    key2 = os.urandom(32)
    double_encrypted = aes_encrypt(first_encrypted.decode(), key2)
    return base64.b64encode(double_encrypted).decode(), base64.b64encode(key2).decode()

def double_decrypt(encrypted_data, key2, master_password):
    encrypted_data = base64.b64decode(encrypted_data)
    key2 = base64.b64decode(key2)
    first_layer = aes_decrypt(encrypted_data, key2)

    key1 = generate_key(master_password)
    fernet = Fernet(key1)
    return fernet.decrypt(first_layer.encode()).decode()
