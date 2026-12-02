def choose_next_difficulty(recent_scores: list[int], current: str) -> str:
    if not recent_scores:
        return current
    avg = sum(recent_scores[-3:]) / len(recent_scores[-3:])
    levels = ["easy", "medium", "hard"]
    idx = levels.index(current)
    if avg >= 80 and idx < 2:
        return levels[idx + 1]
    if avg < 45 and idx > 0:
        return levels[idx - 1]
    return current
