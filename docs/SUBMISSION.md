# PondSage AI — submission brief

## One-line pitch
PondSage turns scattered pond measurements into a cautious, context-aware action checklist for small freshwater fish farmers, making uncertainty and missing evidence visible before a farmer acts.

## Problem
Small pond operators often rely on intermittent manual observations and disconnected test readings. A number without species, life stage, unit, sampling time, method or calibration context can be misleading. Generic internet advice can overstate certainty or recommend an intervention that does not fit the farm.

## Solution
PondSage provides a farmer-facing observation workflow that:
1. Captures pond readings and farm context in one place.
2. Checks input validity and highlights missing units, species, life stage, sampling details and calibration.
3. Flags conflicting readings, unusual fish behaviour and power-outage context for escalation.
4. Produces a structured next-step checklist and exportable assessment.
5. Uses an evidence-first policy: no universal threshold, diagnosis, medication, chemical dose or guaranteed outcome without validated source and farm context.

## Why this is different
The product is designed around calibrated uncertainty, not a confident chatbot answer. It makes missing information and limitations part of the output, and keeps the farmer in control. The first implementation is deterministic and inspectable; the Adaption data/model workflow is being developed separately and must pass held-out evaluation before being represented as a trained model.

## Technology
- Python standard-library HTTP server and JSON API.
- Responsive HTML/CSS/JavaScript frontend.
- Adaption Python SDK for dataset generation/adaptation workflow.
- Automated tests and a deterministic safety evaluation suite.

## Current evidence
- Local app and JSON API run end-to-end.
- Five unit tests pass.
- Ten deterministic safety checks pass.
- Adaption API authentication verified.
- A 20-row dataset generation job was submitted with a 2-credit estimate; its completion and row count are pending verification.

## Not yet demonstrated
- A trained/fine-tuned model.
- Improvement over a base model on a held-out evaluation set.
- Validated numeric aquaculture thresholds.
- Field trials, farmer adoption, yield improvement or reduced mortality.
- Public deployment or published model weights.

## Demo flow (about 2 minutes)
1. Open the PondSage home page and explain the evidence-first principle.
2. Submit a sample pond record with species, life stage, pH and dissolved oxygen; show that the app requests missing measurement context instead of inventing a diagnosis.
3. Submit a conflicting-reading case and show the repeat-test checklist.
4. Submit an unusual-fish-behaviour case and show referral language rather than a disease diagnosis.
5. Export the JSON assessment and show its structured fields.
6. Close with the roadmap: source-reviewed dataset, Adaption adaptation, frozen base benchmark, held-out evaluation, and farmer pilot.

## Honest impact statement
PondSage is intended to improve the quality of farm observations and the safety of decisions by making context gaps explicit. No real-world impact has been measured yet.

## Submission timing

The Adaptive Intelligence Challenge build window was recorded as closing on 17 December 2026. The current date is 18 December 2026, so an on-time submission is no longer assured. Check the official submission portal for late-submission acceptance before claiming that the entry was submitted.

## Public links

- Demo: https://pondsage-ai.vercel.app
- Source repository: https://github.com/PSP-YN/PondSage-AI

## Presentation assets

- `submission/PondSage_AI_Pitch_Deck.pptx` — editable six-slide pitch deck.
- `submission/PondSage_AI_Pitch_Deck.pdf` — six-page PDF export.
- `docs/DEMO_SCRIPT.md` — 120-second demo walkthrough.
