# Data Architecture — PondSage-AI

## Live app
The inspected assessment endpoints are stateless. The core accepts a JSON payload and returns a JSON response; no operational user/farm/pond database was observed in these files. This minimizes centralized personal-data exposure but means no shared history, multi-user access or durable follow-up workflow exists.

## Research dataset
- Source: Fish Welfare Initiative, FWI Farm Data — India, CC BY 4.0.
- Dataset card reports 12,431 source rows; 12,421 retained after exclusions and duplicate removal.
- 317 anonymized pond groups.
- Group split: 7,855 train / 2,243 validation / 2,323 held-out test.
- Pond IDs used in-memory for group splitting and not exported.
- Staff names, free-text notes, farmer actions, amounts and post-action outcomes excluded.
- Separate ammonia fields kept separate due protocol changes.
- Retracted Nellore period is excluded and contamination is asserted against.

## Data risks
The dataset is from Eluru and Nellore, Andhra Pradesh, not a representative Karnataka sample. The target label reflects the source programme's historical criteria and measurement protocols, not independent biological ground truth.

If user history is introduced, add farm/pond ownership, consent version, source, time, units, calibration and retention controls. No raw farmer or pond data should be sent to external LLMs without explicit approval and data controls.

No database was queried or modified during this audit.