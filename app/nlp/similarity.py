from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def lexical_similarity(a: str, b: str) -> float:
    if not a.strip() or not b.strip():
        return 0.0
    matrix = TfidfVectorizer(ngram_range=(1, 2)).fit_transform([a, b])
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])

def semantic_similarity(a: str, b: str, model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> float:
    try:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(model_name)
        embeddings = model.encode([a, b], normalize_embeddings=True)
        return float(embeddings[0] @ embeddings[1])
    except ImportError:
        return lexical_similarity(a, b)
