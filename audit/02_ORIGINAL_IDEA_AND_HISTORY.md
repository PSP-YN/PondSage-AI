# Original Idea and History — PondSage-AI

## Reconstructed intent
Help small freshwater aquaculture farmers organize water-quality observations, identify missing sampling context and measurement-quality issues, and prepare a cautious checklist for a fisheries-extension conversation. The product prioritizes evidence and measurement quality rather than issuing automatic treatment instructions.

## Evolution evidenced in repository
- The farmer-facing app is a deterministic evidence-checking prototype using pH, temperature, DO, TAN and nitrite input ranges.
- The core asks for species, life stage, units/method, sample time/location and calibration confirmation.
- It flags conflicts, symptoms and power outages with conservative follow-up guidance.
- A separate research track uses FWI Farm Data — India to reproduce a programme-specific historical in-range label.
- The LLM/adaptation track is explicitly rejected for training after enhanced completions failed source-label fidelity checks.

## Important split
PondSage's public app, tabular classifier and rejected Adaption enhancement are separate assets. The RandomForest is not connected to the live assessment. No trained LLM or LoRA checkpoint exists.

## Unknowns
No structured farmer interview evidence, fisheries-expert sign-off, Kannada technical validation, representative Karnataka dataset, field pilot, paid customer, renewal or measurable farm outcome was verified.