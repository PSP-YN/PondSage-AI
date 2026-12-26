# Test Evidence — PondSage-AI

Test assets:
- Five unittest methods in tests/test_app.py.
- Ten deterministic safety behavior cases in scripts/evaluate.py.
- Research training/evaluation script compares majority, logistic regression, RandomForest and ExtraTrees, selects on validation macro-F1, then reports pond-group held-out test and a separate temporal check.

Audit-session result:
- unittest: NOT RUN.
- scripts/evaluate.py: NOT RUN.
- Dataset validation/build: NOT RUN.
- Model training/evaluation: NOT RUN.
- Vercel API/browser acceptance: NOT RUN.
- Kannada/expert validation: NOT RUN.
- Farmer field pilot: NOT RUN.

Project-reported model metrics are in docs/MODEL_CARD.md and reports/fwi_classifier_evaluation.md, but were not independently reproduced here.