from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.crypto_utils import decrypt_seed
from app.storage import save_seed, load_seed
from app.totp_utils import generate_totp_code, verify_totp_code

app = FastAPI()

class SeedRequest(BaseModel):
    encrypted_seed: str

class VerifyRequest(BaseModel):
    code: str

@app.post("/decrypt-seed")
def decrypt_seed_endpoint(body: SeedRequest):
    try:
        seed_hex = decrypt_seed(body.encrypted_seed)
        save_seed(seed_hex)
        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate-2fa")
def generate_2fa():
    try:
        seed = load_seed()
        code, valid_for = generate_totp_code(seed)
        return {"code": code, "valid_for": valid_for}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/verify-2fa")
def verify_2fa(body: VerifyRequest):
    if not body.code:
        raise HTTPException(status_code=400, detail="Missing code")

    try:
        seed = load_seed()
        valid = verify_totp_code(seed, body.code)
        return {"valid": valid}
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Seed not set")
