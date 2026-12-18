# PondSage FWI Historical Range-Label Classifier

This is a scikit-learn research artifact for reproducing the historical `Is WQ in range?` label in the Fish Welfare Initiative's Alliance for Responsible Aquaculture (ARA) dataset.

## Important scope restriction

**This model does not diagnose fish health, establish universal water safety, recommend treatment, or trigger farm interventions.** It predicts only a programme-specific historical source label from records in Eluru and Nellore, Andhra Pradesh. The label is not independently adjudicated biological ground truth and source criteria / ammonia methods changed over time. Do not deploy this classifier in a farmer-facing workflow without domain-expert review and prospective validation.

## Evaluation

Held-out test set with pond-group isolation:

- Accuracy: 0.9811
- Balanced accuracy: 0.9709
- Macro-F1: 0.9692
- Majority-class baseline macro-F1: 0.4478
- Logistic regression baseline macro-F1: 0.7081

The strong result measures reproduction of a label derived from the same programme's measurements; it must not be interpreted as fish-health accuracy or generalizable water-quality performance. Full metrics and confusion matrix are in `evaluation.json`.

## Dataset

Fish Welfare Initiative. (2026). *FWI Farm Data — India (June 2021–August 2026).* https://github.com/fish-welfare-initiative/fwi-farm-data-india

Licensed CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

Preprocessing, privacy minimization, exclusions, split methodology and limitations are documented in the source project at `docs/FWI_DATASET_CARD.md`.

## Runtime

Python 3.12, scikit-learn 1.10.0, joblib 1.6.0, pandas 3.1.2, NumPy 2.5.5. The `.joblib` artifact is Python pickle-based: load only from this trusted repository and do not load untrusted joblib files.

Install compatible dependencies and run:

```bash
python -m pip install scikit-learn==1.10.0 joblib==1.6.0 pandas==3.1.2 numpy==2.5.5
python predict_fwi_record.py --input sample_record.json
```

Input fields are listed in `predict_fwi_record.py`. Missing features are imputed by the pipeline; missing values do not make a prediction reliable.
