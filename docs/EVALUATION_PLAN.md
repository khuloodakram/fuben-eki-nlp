# Evaluation Plan

## Challenge validity
- Single-error validity rate: proportion of reviewed challenges with exactly one defensible error.
- Answer-key agreement: agreement between independent subject reviewers.
- Ambiguity rate: challenges for which reviewers disagree on intended correction.

## Student-answer evaluation
Compare system scores with two human raters using:
- macro F1 for categorical rubric labels
- Spearman correlation for ordinal reasoning scores
- Cohen's kappa / weighted kappa for rater agreement

## Baselines
1. TF-IDF + Logistic Regression / SVM
2. Word2Vec + BiLSTM
3. Sentence-BERT embeddings + shallow classifier

Report precision, recall, F1, confusion matrices, and performance by error type and language proficiency. Do not report training-set accuracy as model performance.
