# PondSage derived research data

All derived records are generated from the **FWI Farm Data — India** repository by Fish Welfare Initiative, released under **CC BY 4.0**.

Required attribution: Fish Welfare Initiative. (2026). *FWI Farm Data — India (June 2021–August 2026).* https://github.com/fish-welfare-initiative/fwi-farm-data-india
Licence: https://creativecommons.org/licenses/by/4.0/

Changes: the main `water_quality.csv` file is filtered, exact duplicates removed, privacy-minimized, and transformed into model-ready and instruction/response formats. Pond IDs are used only in-memory to assign pond-group splits; they are not exported. Staff names, free-text notes, corrective actions and dosages, and post-action outcomes are excluded. The separately published retracted Nellore file is never used.

## Files

- `fwi_field_records.csv`: sanitized tabular features, source label, and pond-group split.
- `fwi_instruction_dataset.csv`: all unique prompt/response pairs with split metadata.
- `fwi_adaption_train.csv`: train-only prompt/completion pairs uploaded to Adaption.
- `fwi_llm_eval_validation.csv`: balanced validation set, not used for training.
- `fwi_llm_eval_test.csv`: balanced final test set, not used for training.
- `preprocessing_report.json`: row counts, split counts, features and caveats.

The target is only FWI's historical `Is WQ in range?` field. It is not a universal fish-health or water-safety label. See `docs/FWI_DATASET_CARD.md` before reuse.
