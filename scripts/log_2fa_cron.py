#!/usr/bin/env python3
import base64, pyotp, sys
from datetime import datetime, timezone

SEED_PATH = "/data/seed.txt"

# 1. Read hex seed
try:
    with open(SEED_PATH, "r") as f:
        seed_hex = f.read().strip()
except FileNotFoundError:
    print(f"{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')} - ERROR: Seed not found")
    sys.exit(1)

# 2. Convert hex → base32 and generate TOTP
raw = bytes.fromhex(seed_hex)
b32 = base64.b32encode(raw).decode().replace("=", "")

totp = pyotp.TOTP(b32, digits=6, interval=30)
code = totp.now()

# 3. Timestamp in UTC
timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

# 4. Output formatted line
print(f"{timestamp} - 2FA Code: {code}")
