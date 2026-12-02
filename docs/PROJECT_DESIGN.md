# Project Design

## Problem
Students often accept plausible AI-generated or textbook-like statements without verifying them. The platform makes verification an active learning task.

## Objectives
1. Ingest educational text.
2. Identify key concepts and candidate factual statements.
3. Present validated single-error challenges.
4. Evaluate error detection, explanation, correction, and reasoning.
5. Adapt challenge difficulty.

## Non-goals for the first release
- Fully autonomous generation of arbitrary scientific misinformation.
- Claiming to measure general intelligence or critical thinking from a single answer.
- Arabic support before building and evaluating Arabic resources.
- Training a large language model from scratch.

## Safety and quality
Every challenge has an answer key, source note (to be added for each production item), error category, and human review status. Challenges without a verified single error must not be published. The system should reveal answer keys only after submission or teacher review.
