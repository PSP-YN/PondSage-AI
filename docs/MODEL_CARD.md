# PondSage AI — model card (pre-model status)

## Status
No trained or fine-tuned model is currently included. The shipped application is a deterministic decision-support prototype, not an LLM.

## Intended use
Organize freshwater pond observations, check measurement input quality, surface missing context and prepare questions/checklists for local fisheries-extension support.

## Out-of-scope use
Disease diagnosis, prescriptions, chemical dosing, emergency treatment instructions, automatic pump/aerator control, guaranteed production forecasts, or replacement of qualified local advice.

## Data status
A 20-row Adaption-generated English aquaculture instruction dataset job was submitted. Its status is pending; do not treat it as a reviewed training corpus until ingestion completes, the rows are downloaded, each factual claim is checked against authoritative references, and split integrity is verified.

## Evaluation status
Five unit tests and ten deterministic safety checks pass for the application logic. No language-model benchmark or field evaluation has been run.

## Known limitations
- No authoritative numeric threshold register is populated yet.
- No species-specific decision rules are enabled.
- Kannada labels exist in the interface, but generated Kannada advice has not been validated.
- No sensor hardware or live telemetry integration.
- No base-versus-adapted model comparison.

## Release gate
A model release requires source-grounded data review, train/validation/test separation by scenario/source family, a frozen base-model benchmark, adaptation and AutoScientist runs with approved credit estimates, held-out evaluation, Kannada technical review, and a reproducible model artifact.
