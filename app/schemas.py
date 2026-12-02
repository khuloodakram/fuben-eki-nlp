from pydantic import BaseModel, Field
from typing import Literal

class AnswerRequest(BaseModel):
    challenge_id: str
    detected_error: str = Field(min_length=1, max_length=1000)
    explanation: str = Field(min_length=1, max_length=3000)
    correction: str = Field(min_length=1, max_length=2000)

class ChallengePublic(BaseModel):
    id: str
    topic: str
    difficulty: Literal["easy", "medium", "hard"]
    statement: str
    prompt: str

class EvaluationResult(BaseModel):
    total_score: int
    detection_score: int
    explanation_score: int
    correction_score: int
    reasoning_score: int
    feedback: list[str]
    next_difficulty: str
    hint: str | None = None
