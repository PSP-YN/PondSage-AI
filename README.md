# PondSage AI

**Evidence-first pond decision support for small freshwater aquaculture farms.** PondSage helps farmers organize water-quality observations, identify missing context and measurement-quality problems, and prepare a safe checklist for follow-up with fisheries-extension staff.

## Live demo

**Public demo:** https://pondsage-ai.vercel.app  
**Source:** https://github.com/PSP-YN/PondSage-AI

## What works in this repository

- Local web application with responsive measurement form and English/Kannada interface labels.
- Python HTTP API with numeric input validation, context checks, sensor plausibility checks, conflict flags, and safe referral messaging.
- JSON export and browser print/PDF workflow.
- Automated unit tests and deterministic safety evaluation suite.
- Adaption API integration scaffold; a 20-row synthetic pilot was generated and inspected but rejected for training/public release because the provider score declined and safety/source review is incomplete (see `docs/ADAPTION_STATUS.md`).

## Run locally

```bash
cd /home/psp/projects/PondSage-AI
python3 scripts/server.py --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765`.

Run checks:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/evaluate.py
curl -fsS http://127.0.0.1:8765/health
```

## Adaption workflow

The project uses Adaption's SDK from the local `.venv` (install with `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`). The API key is stored in `.env`, which is excluded by `.gitignore`. Never commit or share that file. The current pilot generation request is a 20-row English aquaculture instruction dataset. The 20-row pilot completed and was downloaded for inspection. It is not approved for training or release: its reported score decreased from 9.0 to 8.6, and generated content still needs source and expert safety review. No Adaptive Data or AutoScientist training was launched. Credit-consuming runs require a fresh estimate and separate approval.

## Deployment

The frontend and Python API are deployed on Vercel. Public access was verified with HTTP 200 for the page, health endpoint, and a POST assessment request. Deployment protection was disabled for this project so judges can open the demo without signing in.

## Challenge timing

The Adaptive Intelligence Challenge build window was recorded as closing on 17 December 2026. This project was assembled on 18 December 2026; check the official portal for late-entry acceptance. A public demo and source repository do not mean the challenge entry has been submitted.

## Important status and limitations

This repository currently contains a **working deterministic prototype**, not a trained or fine-tuned AI model. The local evaluation measures input validation and safety messaging only; it is not a base-vs-adapted model benchmark or evidence of improved aquaculture advice. The synthetic Adaption pilot completed but was not accepted for training or release; it is not source-verified. Do not claim model training, field validation, scientific accuracy, live sensor integration, or production readiness until those steps are independently completed.

The prototype deliberately does not apply universal numeric water-quality thresholds, diagnose disease, prescribe chemicals/medication, control aerators/pumps, or guarantee yield. Species, life stage, units, sampling time, test method, calibration, culture system, and local extension guidance matter.

## Project evidence

- Dataset specification: `docs/DATASET_SPEC.md`
- Evidence register: `docs/SOURCES.md`
- Adaption workflow docs: `docs/adaptive-data.md`, `docs/quickstart.md`
- Current Adaption job status and acceptance review: `docs/ADAPTION_STATUS.md`
- Final submission copy: `submission/FINAL_SUBMISSION.md`
- Pitch deck: `submission/PondSage_AI_Pitch_Deck.pptx` and PDF export.
- Local deterministic evaluation: `reports/local-evaluation.json`
