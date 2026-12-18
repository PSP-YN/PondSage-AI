# Adaption job status and acceptance review

- SDK: `adaption==0.21.0` (local virtual environment).
- API authentication: verified. The API key remains in the local, ignored `.env` file.
- Dataset generation: completed for 20 English freshwater aquaculture instruction examples.
- Dataset ID: `6289ff3f-f8ec-4c71-9e2d-412a7d2626ab`.
- Final status: `succeeded`; 20 rows; all rows downloaded locally as JSONL for inspection.
- Adaption-reported evaluation: grade B before and after; score 9.0 before, 8.6 after (-4.4%).
- Generation estimate: 2 credits. The actual account debit has not been independently verified.
- Acceptance decision: **not accepted for training or public release**. The evaluation score declined, and a preliminary heuristic scan flagged multiple generated answers for treatment-related language, unverified claims, or numeric-unit/dose patterns. These are review flags, not proof of a specific unsafe instruction; full expert review is still required.
- Raw generated data is retained locally for review and is excluded from Git and the submission archive.
- Adaptive Data, AutoScientist, model training, benchmark runs, and model publishing: not launched.
- No model checkpoint, Hugging Face release, or Kaggle release exists.

## Why the generated dataset is not included

The generated examples are synthetic and have not been verified against authoritative aquaculture references or reviewed by a qualified fisheries expert. The provider's score decreased rather than improved. Publishing or training on these examples now would overstate evidence quality. The deterministic prototype therefore remains the submission artifact; it is not represented as a trained AI model.

## Reproducibility and next gate

The dataset can be retrieved using the ID above. Before any training, each example needs source verification, unit/context review, species-specific review, and safety review by an aquaculture subject-matter expert. Any subsequent credit-consuming operation requires a fresh cost estimate and explicit approval.
