import streamlit as st
import requests
import os

API = os.getenv("API_URL", "http://127.0.0.1:8000")
st.set_page_config(page_title="Fuben-eki NLP", page_icon="🧠", layout="centered")
st.title("🧠 Fuben-eki NLP")
st.caption("Learn to question, verify, explain, and correct.")

try:
    challenges = requests.get(f"{API}/challenges", timeout=5).json()
except Exception:
    st.error("API is not running. Start it with: uvicorn app.main:app --reload")
    st.stop()

if not challenges:
    st.warning("No challenges available.")
    st.stop()

topics = sorted(set(c["topic"] for c in challenges))
topic = st.selectbox("Topic", topics)
filtered = [c for c in challenges if c["topic"] == topic]
challenge = st.selectbox("Challenge", filtered, format_func=lambda c: f'{c["id"]} — {c["difficulty"]}')
st.subheader(challenge["topic"])
st.info(challenge["statement"])
st.write(challenge["prompt"])

with st.form("answer"):
    detected = st.text_area("What is the incorrect claim?")
    explanation = st.text_area("Why is it incorrect?")
    correction = st.text_area("Write the corrected statement.")
    submitted = st.form_submit_button("Submit answer")
if submitted:
    if not all([detected.strip(), explanation.strip(), correction.strip()]):
        st.warning("Complete all three fields.")
    else:
        response = requests.post(f"{API}/answers/evaluate", json={"challenge_id": challenge["id"], "detected_error": detected, "explanation": explanation, "correction": correction}, timeout=30)
        if response.ok:
            result = response.json()
            st.metric("Score", f'{result["total_score"]}/100')
            st.write("### Feedback")
            for line in result["feedback"]:
                st.write(f"- {line}")
            if result.get("hint"):
                st.warning(f'Hint: {result["hint"]}')
            st.caption(f'Next difficulty: {result["next_difficulty"]}')
        else:
            st.error(response.text)

st.divider()
st.subheader("Analyze your learning material")
uploaded = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
if uploaded and st.button("Analyze document"):
    result = requests.post(f"{API}/documents/analyze", files={"file": (uploaded.name, uploaded.getvalue())}, timeout=60)
    if result.ok:
        data = result.json()
        st.write(data["analysis"])
        with st.expander("Extracted sentences"):
            st.write(data["sentences"])
    else:
        st.error(result.text)
