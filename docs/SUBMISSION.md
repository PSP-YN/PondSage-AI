# PondSage AI — current project brief

## Product

PondSage is an evidence-first workflow for freshwater pond operators. It structures water observations, flags missing context and measurement-quality issues, and prepares a cautious report for follow-up with fisheries-extension professionals. It does not diagnose disease, prescribe treatments, apply universal thresholds, or control equipment.

## Current software evidence

- Public responsive prototype and Python API.
- Five application unit tests pass.
- Ten deterministic input/safety checks pass.
- Kaggle evidence-first demo completed successfully (see public notebook).

## Current data and model evidence

- A sanitized dataset derived from Fish Welfare Initiative's CC BY 4.0 FWI Farm Data — India contains 12,421 usable field records from 317 pond groups.
- 12,391 unique instruction/response pairs were prepared; 7,833 training rows were uploaded to Adaption. Separate 300-row validation and 400-row balanced test sets remain outside training.
- A local RandomForest classifier predicts the source programme's historical `Is WQ in range?` flag: held-out pond-group test accuracy 98.11%, macro-F1 0.9692. Majority baseline macro-F1 0.4478; logistic-regression baseline 0.7081.
- This is not a fish-health or universal water-safety model. The label is programme-specific and historically variable.
- Adaption Adaptive Data: the approved 79-credit job completed 7,833/7,833 rows. Provider score declined 4.4% (9.0 to 8.6), and enhanced outputs contain omissions/contradictions against source labels; the processed output is rejected for fine-tuning.
- No Adaption AutoScientist fine-tuned LLM, LoRA checkpoint, or LLM model weights have been produced. The existing released RandomForest classifier is the only trained/released research model. See `reports/adaption_output_audit.md`.

## Public links

- Demo: https://pondsage-ai.vercel.app
- GitHub: https://github.com/PSP-YN/PondSage-AI
- Kaggle demo: https://www.kaggle.com/code/pspyn13/pondsage-ai-evidence-first-demo
- Hugging Face card: https://huggingface.co/pspyn/PondSage-AI

## Evidence boundaries

No field pilot, farmer adoption, expert adjudication, measured yield improvement, mortality reduction, or production readiness is claimed. The local classifier is a research artifact and is not connected to the farmer-facing application.
