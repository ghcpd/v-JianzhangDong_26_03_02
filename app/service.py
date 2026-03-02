import json
from pathlib import Path

# avoid importing settings at module import time; some clients (like tests)
# may not have environment variables configured. Import lazily only when
# an environment value is actually requested.

DATA_FILE = Path("data/input.json")

def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError("Data file not found")

    with open(DATA_FILE, "r") as f:
        return json.load(f)

def get_env():
    # import inside function to avoid configuration errors during module import
    from app.config import settings
    return settings.env