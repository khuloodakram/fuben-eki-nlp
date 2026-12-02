# Fuben-eki NLP
**An NLP-based adaptive critical-thinking learning system**

Fuben-eki presents learners with carefully validated statements containing one intentional, explainable error. Learners identify, explain, and correct the error. The system evaluates each response and adapts challenge difficulty.

> Educational prototype: challenge content is curated and validated. Do not use generated or unreviewed incorrect statements as authoritative learning material.

## Current implementation
- PDF/TXT ingestion and text preprocessing (spaCy optional; regex fallback).
- Sentence extraction and TF-IDF concept ranking.
- Curated, one-error challenge bank with explicit answer keys.
- Student response evaluation using lexical baseline and optional Sentence-BERT embeddings.
- Hint ladder and rule-based adaptive difficulty.
- FastAPI backend and Streamlit learner interface.
- Unit tests and an optional BiLSTM training scaffold.

## Quick start
Python 3.10–3.12 recommended.

```bash
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --reload
```
In another terminal: `streamlit run ui/streamlit_app.py`.

## Limitations
The challenge bank is small and requires instructor review. TF-IDF and Sentence-BERT similarity are signals, not reliable measures of reasoning by themselves. The included BiLSTM scaffold needs a sufficiently large human-labelled dataset before meaningful evaluation. This is an English-first prototype.

Run tests with `pytest -q`.
