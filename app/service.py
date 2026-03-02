import json
from pathlib import Path

DATA_FILE = Path("data/input.json")

def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError("Data file not found")

    with open(DATA_FILE, "r") as f:
        return json.load(f)

def get_env():
    # Import settings lazily to avoid requiring environment variables when importing this module.
    from app.config import settings

    return settings.env