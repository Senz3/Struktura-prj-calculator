from .logger_setup import setup_logging
from  pathlib import Path
import json
BASE_JSON_DIR = Path(__file__).parent.parent
JSON_DIR = BASE_JSON_DIR / "config.json"
class ApppError(Exception):
    """Неверная операция"""

class InvalidOPError(ApppError):
    pass

def check_op(op):
    with open(JSON_DIR, encoding="utf-8") as f:
        file_config = json.load(f)
        print(file_config)
    if op not in file_config["op"]:
        raise InvalidOPError(f"Неверная операция: {op} ")
    return op
def calculator(a,op,b):
        if op=="+":
            return a+b
        elif op=="-":
            return a-b
        elif op=="*":
            return a*b
        elif op=="/":
            return a/b
        elif op=="^":
            return a**b