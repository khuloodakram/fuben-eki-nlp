# Data and Annotation Plan

Each record should include:
- `id`, `topic`, `difficulty`
- `source_reference` and `reviewer`
- `correct_statement`
- `incorrect_statement`
- `error_type`, `error_span`
- `explanation`, `correction`
- `hints`
- `review_status`

Recommended annotation workflow:
1. Select a short, authoritative source passage.
2. Write the factual claim in a concise form.
3. Create exactly one alteration.
4. Have a second reviewer independently identify and correct it.
5. Reject ambiguous, multi-error, or context-dependent examples.
6. Split train/validation/test by source or topic, not random near-duplicate sentences.

Starter records are illustrative computing examples and require instructor review before classroom use.
