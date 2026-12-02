from app.data_store import get_challenge
from app.nlp.similarity import lexical_similarity, semantic_similarity

def evaluate_answer(challenge_id: str, detected_error: str, explanation: str, correction: str) -> dict:
    item = get_challenge(challenge_id)
    if not item:
        raise ValueError("Unknown challenge.")
    detection_sim = max(lexical_similarity(detected_error, item["incorrect_statement"]), lexical_similarity(detected_error, item["error_span"]))
    explanation_sim = semantic_similarity(explanation, item["explanation"])
    correction_sim = semantic_similarity(correction, item["correct_statement"])
    detection = 25 if detection_sim >= 0.12 else 0
    explain = round(30 * max(0.0, min(1.0, explanation_sim)))
    correct = round(25 * max(0.0, min(1.0, correction_sim)))
    reasoning = 20 if len(explanation.split()) >= 8 and explanation_sim >= 0.35 else (8 if len(explanation.split()) >= 5 else 0)
    total = detection + explain + correct + reasoning
    feedback = ["You identified the target issue." if detection else "Your description does not yet identify the specific incorrect claim.", "Your explanation is close to the reference reasoning." if explain >= 18 else "Explain the underlying concept, not only that the statement is incorrect.", "Your correction is close to the verified correction." if correct >= 15 else "State the corrected fact precisely."]
    difficulty = item["difficulty"]
    next_difficulty = "medium" if total >= 75 and difficulty == "easy" else "hard" if total >= 75 and difficulty == "medium" else difficulty
    hint = None if total >= 75 else item["hints"][0]
    return {"total_score": total, "detection_score": detection, "explanation_score": explain, "correction_score": correct, "reasoning_score": reasoning, "feedback": feedback, "next_difficulty": next_difficulty, "hint": hint}
