import json
import os
from datetime import datetime

MEMORY_FILE = "incident_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_incident(record):
    memory = load_memory()
    memory.append(record)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)
