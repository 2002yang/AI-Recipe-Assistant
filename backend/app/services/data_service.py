# app/services/data_service.py
import json
from pathlib import Path
from typing import List, Dict

DATA_PATH = Path("data/recipes.json")


def load_recipes() -> List[Dict]:
    """
    统一的数据访问层
    """
    with open(DATA_PATH, encoding="utf-8") as f:
        return json.load(f)
