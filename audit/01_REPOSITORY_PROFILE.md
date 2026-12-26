# Repository Profile — PondSage-AI

Audit snapshot: 26 December 2026 (Asia/Kolkata). Repository: PSP-YN/PondSage-AI. Default branch: master. Recursive tree: 79 paths, not truncated. Portfolio score: 65/100, relative company/revenue priority.

## Product identity
PondSage is an evidence-first pond decision-support prototype for small freshwater aquaculture farms. The live deterministic app collects water-quality measurements and context, checks basic plausibility and missing information, flags conflicting observations and directs farmers to fisheries-extension support. It does not diagnose disease, prescribe treatments or control equipment.

## Separate research artifact
The repository also contains a separate RandomForest classifier trained to reproduce the historical Fish Welfare Initiative programme label “Is WQ in range?”. It is not integrated into the farmer-facing app. Model weights were released on Hugging Face and Kaggle as research artifacts.

## Stack and components
- Deterministic Python assessment core in pondsage_core.py.
- Lightweight Python WSGI API and local ThreadingHTTPServer.
- HTML/CSS/JavaScript web UI.
- Research pipeline using pandas, scikit-learn, joblib and NumPy.
- FWI dataset preprocessing, pond-group splitting, baseline comparison and evaluation.
- Public evidence docs, model card, dataset card, Vercel deployment config, Kaggle notebook and Hugging Face model files.

## Evidence boundary
The README states that there is no expert adjudication, farmer pilot, field validation, measured yield improvement, mortality reduction, paying customer or production readiness. This audit reviewed selected product, dataset, model, API, test and business documents; no tests or live user journeys were run.