# PKI-Based 2FA Microservice  
### Public-Key Cryptography • Docker • FastAPI • TOTP • Cron Jobs

This project implements a complete **PKI-secured Two-Factor Authentication microservice**, built according to the assignment specifications. It uses RSA encryption, RSA-PSS signatures, Docker containerization, time-based OTP generation, and a cron-driven logging system.

---

## 🚀 Features

### 🔐 **1. RSA-4096 Student Key Pair**
- Generated using OpenSSL
- Public exponent 65537
- PEM format (`student_private.pem`, `student_public.pem`)
- Committed to repository as required

### 🔑 **2. Instructor Public Key**
Used to encrypt commit signatures and verify identity.

### 🔒 **3. Encrypted Seed Retrieval (Instructor API)**
- Deterministic seed returned based on  
  `student_id` + `github_repo_url`
- Stored locally as `encrypted_seed.txt`
- Decrypted with RSA-OAEP-SHA256 inside container

---

## ⏱️ **4. TOTP (Time-Based One-Time Password)**
- Algorithm: SHA-1  
- Digits: 6  
- Period: 30 seconds  
- Seed is converted from **hex → bytes → base32**

---

## 🐳 **5. Dockerized Microservice**
Includes:
- Multi-stage Docker build
- FastAPI server on port **8080**
- Cron job running every minute  
- Persistent volumes:
  - `/data` for `seed.txt`
  - `/cron` for cron logs

---

## ⏲️ **6. Cron Job (Every Minute)**
Logs TOTP codes to:

```
/cron/last_code.txt
```

Format:  

```
YYYY-MM-DD HH:MM:SS - 2FA Code: XXXXXX
```

Timezone: **UTC**

---

# 📁 Project Structure

```
.
├── app/
│   ├── main.py
│   ├── crypto_utils.py
│   ├── totp_utils.py
│   └── __init__.py
├── scripts/
│   └── log_2fa_cron.py
├── cron/
│   └── 2fa-cron
├── student_private.pem
├── student_public.pem
├── instructor_public.pem
├── encrypted_seed.txt (NOT committed)
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# 🧪 API Endpoints

### ▶ **POST /decrypt-seed**
Decrypts instructor-provided encrypted seed  
**Body:**
```json
{
  "encrypted_seed": "<base64_string>"
}
```

### ▶ **GET /generate-2fa**
Returns the current valid TOTP code  
Example:
```json
{
  "code": "123456",
  "valid_for": 17
}
```

### ▶ **POST /verify-2fa**
Verifies a submitted TOTP code  
**Body:**
```json
{
  "code": "123456"
}
```

---

# 🐳 Docker Usage

### **Build**
```
docker compose build
```

### **Run**
```
docker compose up -d
```

### **Check Cron Output**
```
docker exec pki-service cat /cron/last_code.txt
```

### **Check Seed Persistence**
```
docker restart pki-service
docker exec pki-service cat /data/seed.txt
```

---

# 🔏 Commit Proof Generation (RSA-PSS Signature)

The script `generate_proof.py`:

1. Reads latest commit hash  
2. Signs hash using:
   - RSA-PSS
   - SHA-256
3. Encrypts signature using instructor public key (RSA-OAEP-SHA256)
4. Outputs Base64 encrypted signature for submission

---

# 📦 (Optional) Docker Hub Image

If pushed, the image URL is:

```
docker.io/<your-username>/pki-2fa:latest
```

---

# ✅ Submission Checklist

| Requirement | Status |
|------------|--------|
| Student RSA keys committed | ✔ |
| Instructor public key committed | ✔ |
| API working | ✔ |
| Cron job running every minute | ✔ |
| `/data` and `/cron` persistent volumes | ✔ |
| Dockerfile & docker-compose.yml correct | ✔ |
| Commit proof generated | ✔ |
| Repository public | ✔ |

---

# 📝 Notes

- Keys in this repo are **ONLY** for assignment use.
- Never reuse these RSA keys in production.
- Seed must never be committed — only stored at runtime.

---

# 🎉 Completed Successfully!

This microservice fully meets all required specifications:
- PKI cryptography  
- Deterministic seed workflow  
- TOTP generation  
- Docker containerization  
- Cron-based automation  
- Commit proof verification  

