import bcrypt
stored_hash = bcrypt.hashpw(b"secret123", bcrypt.gensalt())

# Later during login:
if bcrypt.checkpw(b"secret123", stored_hash):
    print("Password is correct!")
else:
    print("Wrong password.")
