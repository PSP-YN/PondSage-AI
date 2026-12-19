---
license: cc-by-4.0
language:
  - en
tags:
  - aquaculture
  - tabular-classification
  - water-quality
  - research
  - responsible-ai
library_name: sklearn
---

# PondSage AI — research model release

PondSage is an evidence-first aquaculture record workflow. The public farmer-facing application remains a deterministic prototype.

## Released research classifier

The `fwi-range-classifier/` directory contains a scikit-learn RandomForest model artifact, full evaluation metrics, a small sample input and a reproducible prediction script. It predicts only the historical `Is WQ in range?` label recorded by the Fish Welfare Initiative's Alliance for Responsible Aquaculture programme.

Held-out pond-group test: **98.11% accuracy**, **97.09% balanced accuracy**, **0.9692 macro-F1**. Majority baseline macro-F1: 0.4478; logistic regression: 0.7081. These results measure reproduction of a programme-specific historical label, not fish-health accuracy or universal water safety. The artifact is a research release and must not trigger farm interventions.

See [`fwi-range-classifier/README.md`](fwi-range-classifier/README.md) for runtime and limitations, and the project repository's `docs/FWI_DATASET_CARD.md` for data provenance and preprocessing.

## Adaption language-model status

The user-approved Adaption Adaptive Data run completed 7,833/7,833 rows, but its provider score declined from 9.0 to 8.6 (-4.4%). Inspection found enhanced responses that omit or contradict source labels, so the processed output was rejected for fine-tuning. No AutoScientist training run, fine-tuned LLM, or LoRA checkpoint has been produced. The released RandomForest classifier described above is the only trained/released model. See `reports/adaption_output_audit.md` in the GitHub project for details.

## Data and limitations

Derived from Fish Welfare Initiative's FWI Farm Data — India, CC BY 4.0. The separately published retracted Nellore dataset is excluded. The target is a programme-specific operational label, not a diagnosis, treatment trigger, or universal safety classification. No farmer-facing use is approved without expert review and prospective field validation.
