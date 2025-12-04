#!/bin/sh

# Cron job to generate TOTP code every minute
# Store at /cron/last_code.txt

SEED_FILE="/data/seed.txt"
OUTPUT="/cron/last_code.txt"

if [ ! -f "$SEED_FILE" ]; then
    echo "$(date -u '+%Y-%m-%d %H:%M:%S') - ERROR: Seed not found" >> "$OUTPUT"
    exit 1
fi

SEED=$(cat $SEED_FILE)

# Use Python to generate TOTP safely
CODE=$(python3 - <<EOF
import base64, pyotp, time, sys

seed_hex = "$SEED"
raw = bytes.fromhex(seed_hex)
b32 = base64.b32encode(raw).decode().replace("=", "")

totp = pyotp.TOTP(b32, digits=6, interval=30)
print(totp.now())
EOF
)

echo "$(date -u '+%Y-%m-%d %H:%M:%S') - 2FA Code: $CODE" >> "$OUTPUT"
