from fastapi import FastAPI, UploadFile, File, HTTPException
from app.schemas import AnswerRequest
from app.nlp.preprocessing import extract_text_from_file, preprocess
from app.nlp.analyzer import analyze_text
from app.core.error_generator import list_challenges, public_challenge
from app.core.evaluator import evaluate_answer

app = FastAPI(title="Fuben-eki NLP API", version="0.1.0", description="Adaptive critical-thinking learning prototype.")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/challenges")
def challenges(topic: str | None = None, difficulty: str | None = None):
    return [public_challenge(x) for x in list_challenges(topic, difficulty)]

@app.get("/challenges/{challenge_id}")
def challenge(challenge_id: str):
    item = next((x for x in list_challenges() if x["id"] == challenge_id), None)
    if not item:
        raise HTTPException(404, "Challenge not found")
    return public_challenge(item)

@app.post("/documents/analyze")
async def analyze_document(file: UploadFile = File(...)):
    try:
        raw = await file.read()
        text = extract_text_from_file(file.filename or "", raw)
        result = preprocess(text)
        return {"analysis": analyze_text(result["cleaned_text"]), "sentences": result["sentences"][:100]}
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.post("/answers/evaluate")
def evaluate(request: AnswerRequest):
    try:
        return evaluate_answer(request.challenge_id, request.detected_error, request.explanation, request.correction)
    except ValueError as e:
        raise HTTPException(404, str(e))
