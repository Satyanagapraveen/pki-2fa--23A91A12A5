import os

DATA_PATH = "/data/seed.txt"

def save_seed(seed_hex: str):
    os.makedirs("/data", exist_ok=True)
    with open(DATA_PATH, "w") as f:
        f.write(seed_hex)

def load_seed():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError("Seed not set")
    with open(DATA_PATH, "r") as f:
        return f.read().strip()
