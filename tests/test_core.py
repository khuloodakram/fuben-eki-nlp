from app.nlp.preprocessing import clean_text, split_sentences
from app.core.adaptive import choose_next_difficulty
from app.core.error_generator import list_challenges, public_challenge

def test_clean_text():
    assert clean_text(" hello   world \n\n\n test ") == "hello world \n\n test"

def test_sentence_split():
    result = split_sentences("RAM is volatile memory. A stack uses LIFO ordering.")
    assert len(result) == 2

def test_challenge_public_hides_answer():
    item = list_challenges()[0]
    public = public_challenge(item)
    assert "correct_statement" not in public
    assert "explanation" not in public

def test_adaptive_moves_up():
    assert choose_next_difficulty([90, 85, 88], "easy") == "medium"
