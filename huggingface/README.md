---
license: mit
language:
  - en
  - kn
tags:
  - aquaculture
  - decision-support
  - water-quality
  - safety
  - prototype
pipeline_tag: text-generation
---

# PondSage AI — Evidence-First Aquaculture Decision Support

> **Release status: prototype only. No trained or fine-tuned model weights are included in this repository.**

PondSage AI is an early decision-support prototype for freshwater pond aquaculture. Its current implementation is deterministic Python logic, not a language model. It checks measurement input plausibility, surfaces missing context and uncertainty, and prepares cautious monitoring and local-expert referral checklists.

## Intended use

- Organize pond observations and measurements.
- Identify missing species, life-stage, units, sampling and calibration context.
- Flag malformed, implausible or conflicting inputs.
- Prepare monitoring steps and questions for local fisheries-extension support.

## Out of scope

Disease diagnosis, prescriptions, medication, chemical dosing, guaranteed production forecasts, emergency treatment instructions, and automatic pump/aerator control.

## Model and data status

- Model architecture: not applicable; no trained model is released.
- Weights/checkpoints: none.
- Training dataset: none approved for training or public release.
- Adaption pilot: 20 synthetic English examples were generated. The provider-reported score decreased from 9.0 to 8.6; preliminary heuristic review also flagged examples requiring expert review. The pilot was rejected for training and publication.
- Evaluation: 10 deterministic input/safety checks and 5 application unit tests passed. These are not LLM benchmarks and do not establish field effectiveness.

## Limitations

No universal or species-specific water-quality thresholds are applied. No field validation, live sensor integration, trained-model benchmark, or validated Kannada technical generation is available. This prototype must not be used as a substitute for a qualified fisheries professional.

## Reproducibility

The deterministic core and tests are available in the [GitHub repository](https://github.com/PSP-YN/PondSage-AI). The [hosted prototype](https://pondsage-ai.vercel.app) demonstrates the current application.

## Release gate for a future model

A future model release requires source-grounded dataset review, expert review, scenario/source-family-separated train/validation/test splits, a frozen baseline, reproducible training, held-out evaluation, Kannada technical review, and an actual model checkpoint. This repository must be updated only when those artifacts exist.

## License

MIT. See the project repository for the full license text.
