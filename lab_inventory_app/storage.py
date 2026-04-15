import json
from pathlib import Path
from models import LabKit

DATA_FILE = Path("data/inventory_data.json")

def load_data():
    if not DATA_FILE.exists():
        return [], {}

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    kits = [
        LabKit(**k) for k in data.get("kits", [])
    ]

    return kits, data.get("protocols", {})


def save_data(kits, protocols):
    DATA_FILE.parent.mkdir(exist_ok=True)

    data = {
        "kits": [k.to_dict() for k in kits],
        "protocols": protocols
    }

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)