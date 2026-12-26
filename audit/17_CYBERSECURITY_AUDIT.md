# Cybersecurity and Safety Review — PondSage-AI

Scope: selected Python core/API, dataset/model cards and evaluation docs. Not a penetration test or fisheries safety assessment.

## Positive controls
- Deterministic evidence checks; no diagnosis or treatment.
- Numeric values checked for finiteness and basic plausibility ranges.
- Missing species/life stage/units/time/calibration surfaced as findings.
- API request body has 20KB cap and JSON object validation.
- Research dataset excludes names, pond IDs, free-text notes and action/outcome fields from exported features.
- Pond-group splits avoid the same pond in train/validation/test.
- CC BY 4.0 source attribution recorded.
- Adaption enhanced completions rejected due label fidelity problems.

## Findings
| ID | Severity | Finding | Remediation |
|---|---|---|---|
| PS-SEC-01 | High if public API exposed | Public assessment endpoint lacks auth/rate limiting; can be abused for request volume. | Rate limit and quotas; use API gateway or platform controls. |
| PS-SEC-02 | Medium | API returns exception text in client response. | Return generic error; log sanitized detail only. |
| PS-SEC-03 | High for misleading advice | Basic plausibility bounds are not biological safe ranges. | Keep boundary labels explicit; fisheries-expert review before adding thresholds. |
| PS-SEC-04 | High for deployment claims | Research classifier predicts source-programme historical label only. | No farmer intervention; prospective external validation. |
| PS-SEC-05 | Medium | Released joblib is pickle-based; loading untrusted artifact can execute code. | Only load trusted pinned artifact; verify hash/signature and provenance. |
| PS-SEC-06 | Medium | Kannada interface strings not evidence of technical translation review. | Fluent practitioner review and field usability testing. |
| PS-SEC-07 | High if new LLM training is attempted | Adaption output had source-label contradictions. | Do not train from output; require label fidelity review and approved budget. |

No exploit, farm deployment or safety outcome was tested. Do not let a score or flag trigger medication, chemicals, aeration or water exchange.