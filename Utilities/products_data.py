import json
from pathlib import Path
PRODUCTS_PATH = Path(__file__).parent.parent / "TestData" / "products.json"

with open(PRODUCTS_PATH,encoding="utf-8") as file:
    data = json.load(file)

PRODUCTS = data["products"]