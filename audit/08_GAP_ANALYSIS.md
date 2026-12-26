# Gap Analysis — PondSage-AI

## P0 — Safety, evidence and product boundary
- PS-P0-01: Maintain clear separation between live deterministic data-quality assessment and the FWI historical-label classifier. Do not silently connect model output to farm advice.
- PS-P0-02: Validate each numeric input with units, method, sampling time/location, instrument and calibration evidence. Basic plausibility bounds are not species-specific thresholds.
- PS-P0-03: Build a fisheries-expert review process for the wording and escalation guidance, including symptoms and power-outage paths.
- PS-P0-04: Validate English/Kannada terminology with fluent aquaculture practitioners; translated labels alone are not technical localization.
- PS-P0-05: Add API request rate limiting and abuse controls if public hosted endpoint remains open.

## P1 — Research validity
- Reproduce the preprocessing and classifier from a clean Python 3.12 environment.
- Independently inspect source records, exclusions, group split integrity and target label lineage.
- Validate model behavior on external Karnataka ponds and a prospective temporal cohort.
- Measure false-negative burden for the out-of-range class and abstain on out-of-distribution records.
- Evaluate subgroup drift by region, species, life stage, measurement protocol and sampling time.
- Do not fine-tune on the rejected Adaption enhanced-completion field; any new run requires source-label fidelity audit and explicit cost authorization.

## P2 — Product and operations
- Conduct farmer and fisheries-extension discovery.
- Prove the output is understood and supports better evidence capture.
- Establish data consent, retention/export/deletion, support and offline workflow.
- Consider integration with PondIQ as a bounded measurement-quality/advisory checklist only after user evidence; avoid parallel overlapping farm dashboards.