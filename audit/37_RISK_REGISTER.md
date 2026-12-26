# Risk Register — PondSage-AI

| ID | Risk | Severity | Mitigation |
|---|---|---|---|
| PS-R01 | Farmer interprets plausibility flag as safe/unsafe diagnosis | Critical | No universal threshold; explicit limitations and expert referral. |
| PS-R02 | Model label treated as biological ground truth | High | Keep programme-label scope explicit; prospective external validation. |
| PS-R03 | Andhra dataset generalized to Karnataka farms | High | Local dataset, grouped holdouts and expert review. |
| PS-R04 | False-negative model result delays intervention | Critical if deployed | Do not integrate to treatment; conservative abstention and human review. |
| PS-R05 | Bad measurement/unit/calibration data | High | Validate units, test method, time, location and calibration. |
| PS-R06 | Adaption enhanced response contradicts source label | High | Reject output; do not train or release from it. |
| PS-R07 | Joblib/pickle artifact supply-chain attack | Medium | Pinned trusted artifact, hash verification, no untrusted model loads. |
| PS-R08 | Public API abuse | Medium | Rate limits, request quotas, monitoring. |
| PS-R09 | Kannada translation changes technical meaning | High | Fisheries-expert language review. |
| PS-R10 | No farmer willingness-to-pay | High commercial | Partner interviews and paid institutional pilot. |
| PS-R11 | Duplicate product effort with PondIQ | Medium/High | Consolidate into PondIQ as an evidence module if customer discovery supports it. |

Risk levels are preliminary, not an aquaculture safety classification.