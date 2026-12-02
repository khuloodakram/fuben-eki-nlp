from app.data_store import load_challenges

def list_challenges(topic: str | None = None, difficulty: str | None = None):
    items = load_challenges()
    if topic:
        items = [x for x in items if topic.lower() in x["topic"].lower()]
    if difficulty:
        items = [x for x in items if x["difficulty"] == difficulty]
    return items

def public_challenge(item: dict) -> dict:
    return {"id": item["id"], "topic": item["topic"], "difficulty": item["difficulty"], "statement": item["incorrect_statement"], "prompt": "The following statement may contain one scientific or logical error. Identify it, explain why it is wrong, and provide a correction."}
