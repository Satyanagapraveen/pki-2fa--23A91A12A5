import base64
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

# 1. Load private key
with open("student_private.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(
        f.read(),
        password=None
    )

# 2. Read encrypted seed (base64)
with open("encrypted_seed.txt", "r") as f:
    encrypted_b64 = f.read().strip()

encrypted_bytes = base64.b64decode(encrypted_b64)

# 3. Decrypt using RSA-OAEP SHA256 + MGF1-SHA256
try:
    decrypted = private_key.decrypt(
        encrypted_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    seed_hex = decrypted.decode().strip()
    print("✅ Decryption succeeded!")
    print("Decrypted seed:", seed_hex)
    print("Length:", len(seed_hex))

except Exception as e:
    print("❌ Decryption failed:", e)
