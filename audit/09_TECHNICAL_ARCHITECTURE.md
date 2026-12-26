# Technical Architecture — PondSage-AI

## Current architecture
Farmer browser UI → same-origin Python analysis endpoint → deterministic pondsage_core.analyze(payload) → JSON result with measurements, missing-context findings, follow-up checklist and explicit limitations.

A separate research pipeline reads FWI field records, filters and minimizes fields, splits by anonymized pond group, compares baseline classifiers, trains a RandomForest and exports a research artifact. This classifier is not connected to the live farmer app.

The Adaption LLM experiment is another separate pipeline. The generated output was rejected for source-label fidelity and is not a trained model.

## Architecture assessment
- The deterministic core is lightweight and explainable, suitable for a prototype.
- The API returns a stateless assessment; no user, farm, pond or history database is apparent in the inspected endpoints.
- WSGI and local server both process JSON with a 20KB request cap.
- No general auth, tenant scoping, rate limiter or abuse monitoring was found in these selected files.
- Model research has strong provenance documentation but geographic and target-label limitations.

## Target architecture
1. Keep the farmer-facing data quality/evidence layer deterministic.
2. Store optional farm observations only with explicit consent, ownership and retention rules.
3. Keep research predictions offline until prospective regional validation.
4. If a model is later used, return uncertainty and abstain outside training domain; never output treatment or actuation.
5. Add expert-reviewed, species/life-stage/local protocol references as versioned source data, not model-invented numeric thresholds.
6. Integrate with PondIQ only as a separate assessment module using an explicit data contract and farmer/extension workflow.

No cloud LLM is needed for the initial product.