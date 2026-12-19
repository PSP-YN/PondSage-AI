# PondSage AI — model card and release status

## Released application

The public farmer-facing application remains a deterministic evidence-checking prototype. It does not call a trained language model and does not diagnose fish disease, prescribe medication or chemicals, apply universal water-quality thresholds, or control equipment.

## Research model currently trained locally

**Name:** PondSage FWI Range Classifier (research artifact)
**Architecture:** scikit-learn RandomForestClassifier pipeline
**Task:** Predict the historical `Is WQ in range?` label recorded by the Fish Welfare Initiative's Alliance for Responsible Aquaculture programme from measured field-record features.
**Artifact:** released publicly on Hugging Face and Kaggle; local copy at `artifacts/fwi_classifier/pondsage_fwi_range_classifier.joblib`
**Metrics:** `artifacts/fwi_classifier/evaluation.json`
**Dataset card:** `docs/FWI_DATASET_CARD.md`

### Evaluation

- Source records: 12,431.
- Records retained after excluding nine with no numeric measurements and removing one exact duplicate: 12,421.
- Unique anonymized pond groups: 317.
- Split: 7,855 train / 2,243 validation / 2,323 held-out test, grouped by pond.
- Held-out test: 98.11% accuracy, 97.09% balanced accuracy, 0.9692 macro-F1.
- Majority-class baseline: 0.4478 macro-F1 on the same held-out test.
- Logistic-regression baseline: 0.7081 macro-F1 on the same held-out test.
- Temporal holdout (train through 2024, evaluate 2025 onward): 0.9633 macro-F1; out-of-range recall 0.8861. Ponds may overlap in this temporal analysis.

These metrics measure reproduction of a programme-specific historical flag, not biological truth or real-world aquaculture accuracy. The strong score is expected for a label derived from the same measurements. It must not be described as a fish-health prediction or as evidence that a pond is safe.

## Public model-weight releases

- Hugging Face: https://huggingface.co/pspyn/PondSage-FWI-Range-Classifier
- Kaggle: https://www.kaggle.com/models/pspyn13/pondsage-fwi-range-label-classifier/ScikitLearn/sklearn-fwi-range-classifier/2

Both releases contain the same 5.3 MB joblib artifact, evaluation JSON, sample input, prediction script and safety limitations. The Kaggle version was downloaded again and its inference output matched the Hugging Face release.

## Adaption language-model track

- A sanitized training-only dataset of 7,833 prompt/completion pairs was uploaded to Adaption (dataset ID `f0232269-4079-4255-ad57-1789a46dcc34`).
- The user-approved Adaptive Data run completed successfully: output dataset `329b735a-c63e-406c-98cf-744bc9c01145`, 7,833/7,833 rows processed.
- Provider evaluation summary: grade B before and after; score 9.0 before and 8.6 after (-4.4%).
- Export inspection found that generated enhanced responses sometimes omit the known source label or state a conflicting label. The original completion field preserves the source label, but the enhanced completion field is not reliable enough for supervised fine-tuning. The processed output is rejected for training and release.
- Separate balanced evaluation sets are retained locally: 300 validation examples and 400 test examples. Neither was uploaded as training data.
- Adaption recommended Qwen/Qwen3.5-2B with LoRA, one epoch, learning rate 1e-5, rank 16 and alpha 32. This is a recommendation, not a trained model.
- No Adaption AutoScientist run, LoRA checkpoint, or fine-tuned LLM has been produced or released. No additional training spend is authorized by this status update.
- Detailed evidence: `reports/adaption_output_audit.md` and `docs/ADAPTION_STATUS.md`.


## Data provenance and privacy

The derived research data comes from Fish Welfare Initiative's FWI Farm Data — India, licensed CC BY 4.0. Attribution and preprocessing details are in `docs/FWI_DATASET_CARD.md`. Pond IDs are used only in-memory to keep ponds isolated across splits and are not exported. Staff names, free-text notes, corrective actions and amounts, and post-action outcome fields are excluded. The separately published retracted Nellore file is not used; the main file is checked for contamination.

## Intended use

Research on how well a tabular classifier can reproduce a source programme's historical in-range/out-of-range label. It may support offline data-quality research and reproducibility demonstrations.

## Prohibited / out-of-scope use

- Do not use the prediction as a fish-health diagnosis, universal safety classification, or treatment trigger.
- Do not recommend medication, chemicals, dosing, aeration or water exchange from this output.
- Do not present FWI's programme-specific label as a Karnataka or species-independent standard.
- Do not deploy this classifier in the live farmer-facing application without domain-expert review and prospective validation.

## Known limitations

- The source covers Eluru and Nellore, Andhra Pradesh; it is not representative of all Indian aquaculture or Karnataka farms.
- Historical criteria and ammonia measurement protocols changed over time.
- The target is an operational label, not an independently adjudicated ground truth.
- Measurement equipment, sampling time, missingness and repeated pond visits affect model behaviour.
- Kannada technical generation has not been validated.
- No farmer usability study, expert adjudication, prospective field trial, or measured business impact has been completed.

## Reproduction

Use Python 3.12 and install `requirements-ml.txt`:

```bash
python3.12 -m venv .venvs/pondsage-ml
.venvs/pondsage-ml/bin/pip install -r requirements-ml.txt
.venvs/pondsage-ml/bin/python scripts/build_fwi_dataset.py --source /path/to/fwi-farm-data-india/data/water_quality.csv
.venvs/pondsage-ml/bin/python scripts/train_fwi_classifier.py
.venvs/pondsage-ml/bin/python scripts/export_adaption_training.py
```
