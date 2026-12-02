import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "challenge_bank.json"

def load_challenges():
    with DATA_PATH.open(encoding="utf-8") as f:
        return json.load(f)

def get_challenge(challenge_id: str):
    return next((x for x in load_challenges() if x["id"] == challenge_id), None)
