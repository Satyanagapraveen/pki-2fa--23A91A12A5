import json
import requests

STUDENT_ID = "23A91A12A5"  # change if your real student_id is different
GITHUB_REPO_URL = "https://github.com/Satyanagapraveen/pki-2fa--23A91A12A5"
API_URL = "https://eajeyq4r3zljoq4rpovy2nthda0vtjqf.lambda-url.ap-south-1.on.aws"

def request_seed():
    # 1. Read student public key from PEM file
    with open("student_public.pem", "r", encoding="utf-8") as f:
        public_key_pem = f.read()

    # ✅ No manual newline replacement needed.
    # requests + JSON encoder will handle \n correctly.
    payload = {
        "student_id": STUDENT_ID,
        "github_repo_url": GITHUB_REPO_URL,
        "public_key": public_key_pem,
    }

    print("Sending request to instructor API...")
    resp = requests.post(API_URL, json=payload, timeout=15)

    print("HTTP status:", resp.status_code)
    print("Raw response:", resp.text)

    # 4. Parse JSON response
    data = resp.json()
    if data.get("status") != "success":
        print("ERROR from API:", data)
        return

    encrypted_seed = data.get("encrypted_seed")
    if not encrypted_seed:
        print("No 'encrypted_seed' in response!")
        return

    # 5. Save encrypted seed to file
    with open("encrypted_seed.txt", "w", encoding="utf-8") as f:
        f.write(encrypted_seed)

    print("✅ Encrypted seed saved to encrypted_seed.txt")

if __name__ == "__main__":
    request_seed()
