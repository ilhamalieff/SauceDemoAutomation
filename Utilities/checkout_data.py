import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "TestData" / "checkout.json"

with open(DATA_FILE,encoding="utf-8") as file:
    data = json.load(file)

CHECKOUT_POSITIVE = data["checkout_positive"]
CHECKOUT_NEGATIVE = data["checkout_negative"]
