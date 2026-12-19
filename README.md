# PondSage AI

**Evidence-first pond decision support for small freshwater aquaculture farms.** PondSage helps farmers organize water-quality observations, identify missing context and measurement-quality problems, and prepare a safe checklist for follow-up with fisheries-extension staff.

## Live demo

- **Public demo:** https://pondsage-ai.vercel.app
- **Source:** https://github.com/PSP-YN/PondSage-AI
- **Kaggle evidence demo:** https://www.kaggle.com/code/pspyn13/pondsage-ai-evidence-first-demo
- **Hugging Face model + released weights:** https://huggingface.co/pspyn/PondSage-FWI-Range-Classifier
- **Kaggle model + released weights:** https://www.kaggle.com/models/pspyn13/pondsage-fwi-range-label-classifier/ScikitLearn/sklearn-fwi-range-classifier/2

## Product prototype

- Responsive web app with English and Kannada interface labels.
- Python API for numeric input validation, context checks, sensor plausibility checks, conflict flags and cautious referral messaging.
- JSON export and browser print/PDF workflow.
- No universal water-quality thresholds, disease diagnosis, medication, chemical dosing, automatic equipment control or guaranteed outcomes.

## Research model and data

A separate research track now uses the Fish Welfare Initiative's **FWI Farm Data — India** (CC BY 4.0):

- 12,421 sanitized field records from 317 anonymized pond groups.
- 12,391 unique instruction/response examples; 7,833 training examples uploaded to Adaption.
- Pond-group train/validation/test split: 7,855 / 2,243 / 2,323 records.
- A local RandomForest classifier predicts only the source programme's historical `Is WQ in range?` flag.
- Held-out pond-group test: 98.11% accuracy, 97.09% balanced accuracy, macro-F1 0.9692. Majority baseline macro-F1: 0.4478; logistic-regression baseline: 0.7081.

**Interpretation boundary:** this score measures reproduction of FWI's historical programme-specific label. It is not fish-health accuracy, a universal water-safety result, or evidence of treatment effectiveness. The classifier is not connected to the live farmer-facing app.

See [`docs/FWI_DATASET_CARD.md`](docs/FWI_DATASET_CARD.md) for source attribution, licensing, exclusions, split integrity and limitations, and [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md) for the model card and exact evaluation status.

## Adaption LLM status

The sanitized train-only dataset is uploaded to Adaption (`f0232269-4079-4255-ad57-1789a46dcc34`). The user-approved 79-credit Adaptive Data job completed all 7,833 rows in output dataset `329b735a-c63e-406c-98cf-744bc9c01145`. However, the provider evaluation score declined from 9.0 to 8.6 (-4.4%), and inspection found enhanced responses that omit or contradict the source label. The processed output is therefore rejected for fine-tuning. AutoScientist recommends Qwen/Qwen3.5-2B with LoRA, but no AutoScientist training run, fine-tuned LLM, LoRA checkpoint, or LLM weights exist. See `reports/adaption_output_audit.md`.

The previous 20-row synthetic pilot was rejected because its provider score declined from 9.0 to 8.6 and source/safety review was incomplete. It is not used for the current training set.

## Run the web prototype locally

```bash
cd /home/psp/projects/PondSage-AI
python3 scripts/server.py --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765`.

Run application checks:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/evaluate.py
curl -fsS http://127.0.0.1:8765/health
```

## Reproduce the research classifier

Use Python 3.12 and install the pinned ML dependencies:

```bash
python3.12 -m venv /home/psp/.venvs/pondsage-ml
/home/psp/.venvs/pondsage-ml/bin/pip install -r requirements-ml.txt
```

Clone the licensed source dataset, then run:

```bash
/home/psp/.venvs/pondsage-ml/bin/python scripts/build_fwi_dataset.py \
  --source /path/to/fwi-farm-data-india/data/water_quality.csv
/home/psp/.venvs/pondsage-ml/bin/python scripts/train_fwi_classifier.py
/home/psp/.venvs/pondsage-ml/bin/python scripts/export_adaption_training.py
```

To run the released research classifier locally, download its weights from Hugging Face:

```bash
python3 -m pip install huggingface_hub
hf download pspyn/PondSage-AI fwi-range-classifier/pondsage_fwi_range_classifier.joblib --local-dir models/pondsage
python3.12 scripts/predict_fwi_record.py \
  --model models/pondsage/fwi-range-classifier/pondsage_fwi_range_classifier.joblib \
  --input examples/fwi_sample_record.json
```

The same weights are available as a [Kaggle Model](https://www.kaggle.com/models/pspyn13/pondsage-fwi-range-label-classifier/ScikitLearn/sklearn-fwi-range-classifier/2). Full usage and safety limitations are in `release/fwi-range-classifier/README.md`. The prediction must not be used to trigger farm interventions.

## Deployment

The frontend and Python API are deployed on Vercel. Public access was previously verified for the page, health endpoint and assessment endpoint. Deployment protection is disabled for judge/demo access.

## Evidence boundaries

No expert adjudication, farmer pilot, field validation, Kannada technical generation review, measured yield improvement, mortality reduction, paying customer, or production readiness is claimed. The product remains a prototype and the tabular classifier remains a research artifact.

## Project structure

- `pondsage_core.py` — deterministic evidence checks.
- `api/analyze.py` — assessment API.
- `scripts/build_fwi_dataset.py` — source filtering, privacy minimization and group split.
- `scripts/train_fwi_classifier.py` — baseline comparison, model selection and held-out evaluation.
- `scripts/export_adaption_training.py` — train-only upload and balanced held-out evaluation exports.
- `scripts/predict_fwi_record.py` — offline research inference.
- `docs/FWI_DATASET_CARD.md` — source, licence, data quality and limitations.
- `docs/STARTUP_VALIDATION_PLAN.md` — startup validation gates.
- `docs/FARMER_DISCOVERY_GUIDE.md` — farmer/expert interview protocol.
