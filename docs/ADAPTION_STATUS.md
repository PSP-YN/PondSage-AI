# Adaption workflow status

## Previous synthetic pilot

- Dataset ID: `6289ff3f-f8ec-4c71-9e2d-412a7d2626ab`.
- 20 generated examples completed.
- Provider score declined from 9.0 to 8.6 (4.4% regression; grade B).
- The synthetic examples were not accepted for training or release and remain excluded from the current data pipeline.

## FWI field-data training set

- Source: Fish Welfare Initiative, FWI Farm Data — India, CC BY 4.0.
- Local train-only file: `data/processed/fwi_adaption_train.csv`.
- Initial upload dataset ID: `f0232269-4079-4255-ad57-1789a46dcc34`; ingestion succeeded with 7,833 rows.
- Adaptive Data output dataset ID: `329b735a-c63e-406c-98cf-744bc9c01145`.
- Run ID: `dataset-329b735a-c63e-406c-98cf-744bc9c01145-1797623576615`.
- Verified provider status: `succeeded`, 7,833/7,833 rows processed.
- Provider evaluation: score 9.0 before and 8.6 after (-4.4%); grade B before and after.
- Exported output had 7,833 rows. All had `enhanced_completion`; none had a non-empty `enhanced_prompt`.
- Inspection found enhanced responses that omit or contradict the source label. The output is rejected for fine-tuning and release. See `reports/adaption_output_audit.md`.
- Validation and test: separate balanced files (300 validation, 400 test); not uploaded as training data.
- Data preparation excludes pond IDs, staff names, free-text notes, corrective-action instructions/amounts, and post-action outcomes. The retracted Nellore file is excluded and the main file is checked for the retracted period.

## Estimates and model configuration

- Adaptive Data estimate for all 7,833 train rows: 79 credits, approximately 108 minutes.
- User approved the 79-credit run; it completed. Do not describe it as still running.
- AutoScientist recommended `Qwen/Qwen3.5-2B`, LoRA, one epoch, learning rate `1e-5`, rank `16`, alpha `32`, and completion-only loss. This recommendation is not a training run.
- No AutoScientist experiment has been launched, no LoRA checkpoint exists, and no fine-tuned LLM is released.
- No further paid training run is authorized by this status update.

## Next gated actions

1. Keep the processed output for audit only; do not train on `enhanced_completion`.
2. Redesign the source-label task and validate prompt/completion fidelity on a small sample before considering another paid run.
3. Obtain a fresh cost estimate and explicit user authorization before launching another paid run.
4. Compare any future candidate model against the base model on the same untouched 400-row test set, including source-label fidelity and safety checks.
5. Release LLM weights only if the held-out benchmark improves without increasing unsafe or unsupported claims.

The local RandomForest research classifier is a separate model and is already publicly released on Hugging Face and Kaggle.
