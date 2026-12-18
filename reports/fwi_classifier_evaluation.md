# PondSage FWI classifier — evaluation report

## Task
Predict the historical `Is WQ in range?` flag recorded by the Fish Welfare Initiative's Alliance for Responsible Aquaculture programme. This is a source-label reproduction task, not a fish-health diagnosis or universal water-safety classifier.

## Dataset and split

- Source: FWI Farm Data — India, CC BY 4.0.
- Source rows: 12,431.
- Retained rows: 12,421 after excluding nine rows without numeric measurements and removing one exact duplicate.
- Pond groups: 317.
- Train: 7,855 rows / 202 pond groups.
- Validation: 2,243 rows / 51 pond groups.
- Test: 2,323 rows / 64 pond groups.
- Pond groups are mutually exclusive across train, validation and test.
- The retracted Nellore period is absent from the main source file; the builder asserts this remains true.
- Staff names, pond IDs, free-text notes, corrective-action fields and post-action outcomes are not exported as model features.

## Held-out pond-group test

| Model | Accuracy | Balanced accuracy | Macro-F1 |
|---|---:|---:|---:|
| Majority baseline | 0.8110 | 0.5000 | 0.4478 |
| Logistic regression | 0.7921 | 0.7478 | 0.7081 |
| Random forest (selected on validation) | 0.9811 | 0.9709 | 0.9692 |
| Extra Trees | 0.8734 | 0.8451 | 0.8121 |

The selected model improves macro-F1 by 0.5214 absolute points over the majority baseline on this held-out test set. The out-of-range class has precision 0.9458 and recall 0.9544 on the test split.

## Temporal-shift check

Training on records through 2024 and evaluating on records from 2025 onward produced 0.9867 accuracy, 0.9424 balanced accuracy and 0.9633 macro-F1. Out-of-range recall was 0.8861. This temporal split may contain the same ponds on both sides, so it is a forward-in-time check, not an unseen-pond test. The later ammonia fields were not observed in the older training period and were excluded from that temporal model's active features.

## Interpretation

The high score should be expected when learning a programme-defined flag derived from the same measured parameters. It does not show that the model can determine whether fish are healthy, whether water is safe, or which intervention is appropriate. It must not trigger farmer actions.

Full machine-readable metrics: `artifacts/fwi_classifier/evaluation.json`.
