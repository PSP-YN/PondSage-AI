# PondSage AI — project evidence snapshot

## Project title
PondSage AI

## One-line pitch
An evidence-first pond record assistant that helps freshwater aquaculture operators capture observations, surface missing context and prepare better-supported follow-up with fisheries-extension professionals.

## Product prototype
The responsive web application and Python API validate measurements, identify missing species/life-stage/unit/sampling context, flag implausible or conflicting readings, and prepare cautious next steps. It deliberately does not diagnose disease, prescribe medication or chemicals, apply universal thresholds, or control equipment.

## Research data and classifier
The research track uses Fish Welfare Initiative's FWI Farm Data — India under CC BY 4.0. The local preprocessing pipeline retained 12,421 records from 317 anonymized pond groups, excluded records without measurements, removed an exact duplicate, excluded staff/free-text/action fields, and kept train/validation/test splits grouped by pond.

A RandomForest classifier predicts only the source programme's historical `Is WQ in range?` flag. On a held-out pond-group test it achieved 98.11% accuracy, 97.09% balanced accuracy and 0.9692 macro-F1. The majority baseline achieved 0.4478 macro-F1 and logistic regression achieved 0.7081. This is reproduction of a programme-specific label, not fish-health or universal water-safety accuracy.

## Adaption status
A train-only dataset of 7,833 examples was uploaded to Adaption. Adaptive Data was estimated at 79 credits / 108 minutes; no job was launched and no credits were consumed by the estimate. AutoScientist recommended Qwen/Qwen3.5-2B with LoRA. No fine-tuned LLM or LoRA checkpoint exists yet; the training run requires a separate cost estimate and approval.

## Evidence and limitations
- Application unit tests: 5/5 passed.
- Deterministic safety checks: 10/10 passed.
- Research classifier held-out evaluation: documented in `artifacts/fwi_classifier/evaluation.json`.
- No expert adjudication, farmer field trial, Kannada technical review, measured impact, or production readiness is claimed.

## Public links
- Demo: https://pondsage-ai.vercel.app
- GitHub: https://github.com/PSP-YN/PondSage-AI
- Kaggle demo: https://www.kaggle.com/code/pspyn13/pondsage-ai-evidence-first-demo
- Hugging Face card: https://huggingface.co/pspyn/PondSage-AI
