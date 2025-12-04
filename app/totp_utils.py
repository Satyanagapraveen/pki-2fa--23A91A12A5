import time
import pyotp
import base64

def hex_to_base32(hex_seed: str) -> str:
    raw = bytes.fromhex(hex_seed)
    b32 = base64.b32encode(raw).decode().replace("=", "")
    return b32

def generate_totp_code(seed_hex: str):
    b32 = hex_to_base32(seed_hex)
    totp = pyotp.TOTP(b32, digits=6, interval=30, digest="sha1")

    code = totp.now()

    current = int(time.time())
    valid_for = 30 - (current % 30)

    return code, valid_for

def verify_totp_code(seed_hex: str, code: str):
    b32 = hex_to_base32(seed_hex)
    totp = pyotp.TOTP(b32, digits=6, interval=30, digest="sha1")

    # ±1 time window allowed
    return (
        totp.verify(code, valid_window=1)
    )
