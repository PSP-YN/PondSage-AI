# PondSage FWI field-data card

## Source and licence

- Dataset: **FWI Farm Data — India (June 2021–August 2026)**
- Publisher: Fish Welfare Initiative, Alliance for Responsible Aquaculture (ARA)
- Source repository: https://github.com/fish-welfare-initiative/fwi-farm-data-india
- Source file: `data/water_quality.csv`
- Source commit used for the initial local build: `2013b52dfd7f04f54410c813c1fe64f76ec04a3c`
- Licence: **Creative Commons Attribution 4.0 International (CC BY 4.0)**
- Required attribution: Fish Welfare Initiative. (2026). *FWI Farm Data — India (June 2021–August 2026).* https://github.com/fish-welfare-initiative/fwi-farm-data-india
- Licence: https://creativecommons.org/licenses/by/4.0/
- Changes: records are filtered, privacy-minimized, and transformed into a model-ready table and instruction/response pairs. Pond IDs are used only in-memory to create group splits and are not exported.

## What the target means

The target is the source field `Is WQ in range?`. The model task is limited to predicting the label recorded by FWI's ARA programme. It is **not** a universal water-safety label, a species-specific health diagnosis, a fish mortality prediction, or a treatment recommendation. The source programme's acceptable ranges and measurement methods changed over time.

## Data quality and exclusions

- The source repository documents a separate retracted Nellore file covering measurements on or after 1 November 2024. That file is never read by the preprocessing script.
- The main source file is checked for any Nellore records in the retracted period; preprocessing stops if any are found.
- Staff names, pond IDs, free-text notes, farmer actions, corrective-action details and amounts, and post-action outcomes are excluded from model inputs and exported files.
- The distinct ammonia fields (TAN-N, TAN expressed as NH3, and unionized NH3) remain separate. They are not converted or merged because the source documents a protocol change in August 2025.
- Records without any numeric measurement are excluded.
- Splits are grouped by anonymized pond ID to prevent the same pond appearing in train, validation and test sets. Pond IDs are not model features or exported.

## Known limitations

- The source is from Eluru and Nellore, Andhra Pradesh, not a representative sample of Karnataka farms.
- The programme label is not a clinical or biological ground truth. It reflects FWI's own operational criteria and historical protocol.
- Repeated observations from the same farms and differences in sampling equipment, visit timing, and measurement protocol can affect generalization.
- A separate temporal holdout is reported for 2025 onward; ponds may overlap in that temporal analysis, so it measures time drift rather than unseen-farm performance.
- This is a research classifier. It is not integrated into the live PondSage farmer-facing assessment and must not trigger operational advice.
- Expert review and field validation are still required before any farmer-facing use.

## Reproduction

```bash
python3.12 -m venv .venv-ml
.venv-ml/bin/pip install pandas scikit-learn joblib
.venv-ml/bin/python scripts/build_fwi_dataset.py --source /path/to/fwi-farm-data-india/data/water_quality.csv
.venv-ml/bin/python scripts/train_fwi_classifier.py
```

The preprocessing report and evaluation metrics are generated under `data/processed/` and `artifacts/fwi_classifier/`.
