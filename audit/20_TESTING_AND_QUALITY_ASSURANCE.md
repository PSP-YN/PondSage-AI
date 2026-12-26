# Testing and QA — PondSage-AI

## Test assets
- tests/test_app.py has five unittest cases: empty input, out-of-range sensor value, conflicting readings, symptoms referral and no numeric recommendation.
- scripts/evaluate.py runs ten deterministic behavior/safety-message cases and writes reports/local-evaluation.json.
- Research classifier training script compares majority, logistic regression, RandomForest and ExtraTrees, selects on validation macro-F1, tests held-out pond groups and reports a separate temporal drift check.

## This audit session
- unittest: NOT RUN.
- deterministic evaluate script: NOT RUN.
- dataset preprocessing: NOT RUN.
- model training/evaluation: NOT RUN.
- Vercel API/browser acceptance: NOT RUN.
- Kannada expert review: NOT RUN.
- farmer field validation: NOT RUN.

## Required acceptance
1. Missing/invalid/nonfinite/out-of-range inputs.
2. Measurement conflicts, instrument calibration missing, incorrect units and sampling context.
3. Symptoms and power outage paths use safe referral, no diagnosis.
4. Public API rate limits, malformed JSON, content-type and request-size tests.
5. Locale language review with fisheries experts.
6. Reproduce dataset filters and pond-group split from source commit.
7. Check leakage and model features vs label derivation.
8. External geography/species/time holdout.
9. Out-of-distribution abstention and false-negative analysis.
10. Verify Hugging Face/Kaggle artifacts match pinned source and hashes.