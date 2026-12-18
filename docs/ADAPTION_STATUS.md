# Adaption workflow status

## Previous synthetic pilot

- Dataset ID: `6289ff3f-f8ec-4c71-9e2d-412a7d2626ab`.
- 20 generated examples completed.
- Provider score declined from 9.0 to 8.6 (4.4% regression; grade B).
- The synthetic examples were not accepted for training or release and remain excluded from the current data pipeline.

## FWI field-data training set

- Source: Fish Welfare Initiative, FWI Farm Data — India, CC BY 4.0.
- Local train-only file: `data/processed/fwi_adaption_train.csv`.
- Adaption dataset ID: `f0232269-4079-4255-ad57-1789a46dcc34`.
- Ingestion status: `succeeded`; 7,833 rows.
- Validation and test: separate balanced files (300 validation, 400 test); not uploaded as training data.
- Data preparation excludes pond IDs, staff names, free-text notes, corrective-action instructions/amounts, and post-action outcomes. The retracted Nellore file is excluded and the main file is checked for the retracted period.

## Estimates and model configuration

- Adaptive Data estimate for all 7,833 train rows: 79 credits, approximately 108 minutes.
- The request used `estimate=True`; no Adaptive Data job was started and no credits were consumed by that estimate.
- AutoScientist recommended `Qwen/Qwen3.5-2B`, LoRA, one epoch, learning rate `1e-5`, rank `16`, alpha `32`, and completion-only loss. This recommendation is not a training run.
- Training cost has not yet been quoted. No AutoScientist experiment has been launched, no checkpoint exists, and no fine-tuned LLM is released.

## Next gated actions

1. Obtain explicit approval for the 79-credit Adaptive Data run.
2. Run adaptation and inspect row-level changes, score, source-label preservation, and safety constraints.
3. Obtain a separate training-cost estimate or platform quote before launching AutoScientist.
4. Train only after approval; compare the base and adapted model on the same untouched 400-row test set.
5. Release weights only if the held-out benchmark improves without increasing unsafe or unsupported claims.

The 79-credit estimate is not permission to spend. The local RandomForest research classifier is separate from the Adaption language-model track.
