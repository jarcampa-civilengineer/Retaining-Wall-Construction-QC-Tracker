import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "qc_records.json")

def load_records():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return []

def save_records(records):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    temporary = DATA_FILE + ".tmp"
    with open(temporary, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)
    os.replace(temporary, DATA_FILE)
