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

# PondSage AI — research model status

PondSage is an evidence-first aquaculture record workflow. The public farmer-facing demo remains a deterministic prototype.

## Current research model

A local scikit-learn RandomForest classifier has been trained to predict only the historical `Is WQ in range?` label recorded by the Fish Welfare Initiative's ARA programme. The local artifact is currently in `artifacts/fwi_classifier/pondsage_fwi_range_classifier.joblib`; it has not yet been uploaded to this Hugging Face repository.

Held-out pond-group test: 98.11% accuracy, 97.09% balanced accuracy, macro-F1 0.9692. Majority baseline macro-F1: 0.4478. These metrics reflect reproduction of a programme-specific historical label, not fish-health or universal water-safety accuracy.

## Adaption LLM status

A train-only dataset of 7,833 examples has been uploaded to Adaption. Adaptive Data is estimated at 79 credits / 108 minutes, but no adaptation or AutoScientist training job has been launched. No LoRA checkpoint or fine-tuned LLM weights are available yet.

## Data and limitations

Derived from Fish Welfare Initiative's FWI Farm Data — India, CC BY 4.0. See the repository's `docs/FWI_DATASET_CARD.md` for attribution, preprocessing, exclusions, splits and limitations. The separately published retracted Nellore dataset is excluded. The target label is not a diagnosis, treatment trigger, or universal safety classification.

No farmer-facing use is approved without expert review and prospective field validation.
