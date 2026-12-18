# PondSage AI — Submission Brief

## Project title
PondSage AI

## One-line pitch
An evidence-first pond decision-support tool that helps small freshwater aquaculture farmers organize water-quality observations, detect missing or conflicting measurements, and prepare safer follow-up with fisheries-extension staff.

## Problem
Small pond operators often rely on handwritten records, intermittent water tests, and informal advice. A reading without its unit, sampling time, species context, or calibration status can be misleading. Conflicting sensor and manual readings make decisions harder, while generic advice can encourage inappropriate interventions.

## Solution
PondSage AI structures pond observations and checks whether essential context is present before interpreting them. It flags incomplete units, missing species or sampling context, questionable sensor readings, and conflicting measurements. It then produces a cautious checklist of information to verify and when to seek qualified fisheries-extension support. The interface includes English and Kannada labels and can export a report for follow-up.

## What is implemented
- Responsive web interface and Python API.
- Input validation and missing-context checks.
- Sensor plausibility and conflicting-reading flags.
- Cautious escalation messaging; no automatic diagnosis or treatment prescription.
- JSON export and browser print/PDF workflow.
- Public Vercel demo and public GitHub source.

## Technology
Python, HTML, CSS, JavaScript, Vercel, and the Adaption SDK for a documented synthetic-data experiment. The current deployed assessment logic is deterministic; it is not a trained or fine-tuned model.

## Evidence and limitations
- Unit tests: 5/5 passed.
- Deterministic safety checks: 10/10 passed.
- These checks evaluate input handling and safety messaging only. They are not an AI quality benchmark or field validation.
- A 20-row synthetic Adaption dataset generation job completed, but its reported score decreased from 9.0 to 8.6 (grade B). The data was not accepted for training or release because source verification and expert safety review remain incomplete.
- No model training, field trial, measured farmer impact, live sensor integration, or production-readiness claim is made.

## Links
- Live demo: https://pondsage-ai.vercel.app
- Public source: https://github.com/PSP-YN/PondSage-AI
- Public Kaggle notebook: https://www.kaggle.com/code/pspyn13/pondsage-ai-evidence-first-demo (published under the verified `pspyn13` account; latest run reached COMPLETE, and the execution log confirms the core import, sample scenario and input-validation smoke checks passed).
- Hugging Face model card: https://huggingface.co/pspyn/PondSage-AI (prototype card only; no trained weights are released)
- Pitch deck (PDF): https://github.com/PSP-YN/PondSage-AI/blob/master/submission/PondSage_AI_Pitch_Deck.pdf
- Pitch deck (PowerPoint): https://github.com/PSP-YN/PondSage-AI/blob/master/submission/PondSage_AI_Pitch_Deck.pptx
- Demo walkthrough: `docs/DEMO_SCRIPT.md`

## Challenge timing
The recorded final-submission deadline was 17 December 2026. The latest Kaggle run completed on 19 December 2026. Late-entry acceptance must be confirmed by the organizers; this document does not claim portal submission or on-time eligibility.
