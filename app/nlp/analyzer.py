from sklearn.feature_extraction.text import TfidfVectorizer
import re

def extract_keywords(text: str, top_k: int = 12) -> list[dict]:
    sentences = [s for s in re.split(r"[.!?]\s*", text) if len(s.split()) >= 3]
    if not sentences:
        return []
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=500)
    matrix = vectorizer.fit_transform(sentences)
    scores = matrix.sum(axis=0).A1
    terms = vectorizer.get_feature_names_out()
    ranked = sorted(zip(terms, scores), key=lambda x: x[1], reverse=True)[:top_k]
    return [{"term": t, "score": round(float(s), 4)} for t, s in ranked]

def analyze_text(text: str) -> dict:
    return {"sentence_count": len(re.split(r"(?<=[.!?])\s+", text.strip())) if text.strip() else 0, "keywords": extract_keywords(text)}
