import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "TestData" / "users.json"

with open(DATA_FILE,encoding="utf-8") as file:
    data = json.load(file)

LOGIN_POSITIVE = data["login_positive"]
LOGIN_NEGATIVE = data["login_negative"]

