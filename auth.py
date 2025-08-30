import bcrypt
import os
from getpass import getpass

MASTER_PASS_FILE = "master.hash"

def set_master_password():
    print("No master password found. Let's set one.")
    password = getpass("Create master password: ").encode()
    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    with open(MASTER_PASS_FILE, "wb") as f:
        f.write(hashed)
    print("Master password set successfully!")

def verify_master_password():
    if not os.path.exists(MASTER_PASS_FILE):
        set_master_password()
        return True
    password = getpass("Enter master password: ").encode()
    with open(MASTER_PASS_FILE, "rb") as f:
        stored_hash = f.read()
    if bcrypt.checkpw(password, stored_hash):
        print("Access granted.")
        return True
    else:
        print("Access denied.")
        return False
