# Adaption Adaptive Data output audit

**Decision: reject the processed output for fine-tuning and public model release.**

## Provider status

- Input dataset: `f0232269-4079-4255-ad57-1789a46dcc34`.
- Processed output dataset: `329b735a-c63e-406c-98cf-744bc9c01145`.
- Run ID: `dataset-329b735a-c63e-406c-98cf-744bc9c01145-1797623576615`.
- Provider status: `succeeded`; 7,833 of 7,833 rows processed.
- Provider evaluation summary: grade B before and after; score 9.0 before, 8.6 after; reported change -4.4%.
- Exported JSONL: 7,833 rows; fields `prompt`, `completion`, `enhanced_prompt`, `enhanced_completion`.
- `enhanced_prompt` was empty in all exported rows. `enhanced_completion` was populated in all 7,833 rows.
- Original `completion` contained two distinct source-label-preserving templates. The enhanced responses included examples that said the label was not provided even though the paired original completion stated it, and an example that reported “Yes” where the paired original completion stated `out_of_range`.

## Interpretation

Successful processing is not equivalent to successful model-data validation. The negative provider score change and observed source-label fidelity failures make the enhanced completion field unsuitable as a training target. Do not fine-tune on this output or publish an LLM checkpoint derived from it.

The original train-only dataset remains the source of the historical labels. The already trained RandomForest classifier is a separate research artifact and is unaffected by this Adaption result. Its held-out metrics and scope remain documented in `docs/MODEL_CARD.md` and `reports/fwi_classifier_evaluation.md`.

## Next gates

1. Retain the processed output for audit only; do not treat it as a validated training set.
2. If another adaptation attempt is considered, first redesign the prompt/completion construction so the label is explicitly included in the prompt and validate a small sample against source records before spending credits.
3. Obtain a fresh cost estimate and explicit authorization before any new paid run.
4. Require source-label fidelity checks and held-out evaluation before any model release.

No fine-tuned LLM, LoRA checkpoint, or additional model release is claimed.
