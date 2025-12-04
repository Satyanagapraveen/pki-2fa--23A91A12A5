import base64, pyotp, time, sys, os

SEED_FILE = "/data/seed.txt"

if not os.path.exists(SEED_FILE):
    print("ERROR: Seed not found")
    sys.exit(1)

with open(SEED_FILE, "r") as f:
    seed_hex = f.read().strip()

raw = bytes.fromhex(seed_hex)
b32 = base64.b32encode(raw).decode().replace("=", "")

totp = pyotp.TOTP(b32, digits=6, interval=30)
print(totp.now())
