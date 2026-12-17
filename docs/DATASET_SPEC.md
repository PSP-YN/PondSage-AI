# PondSage training dataset specification

## Intended model behaviour

Given a farmer's question and any supplied measurements, produce a concise, cautious explanation and next-step checklist. The model must identify missing variables, units, measurement uncertainty, and context that changes interpretation. It must not fabricate values or present generic thresholds as universally valid.

## Initial scope

- Freshwater pond aquaculture.
- Water-quality interpretation: dissolved oxygen, temperature, pH, total ammonia nitrogen/ammonia, nitrite, alkalinity, hardness, and transparency where supported by sources.
- Operational decision support: what to re-measure, what to monitor, when to seek local fisheries-extension advice, and how to document trends.
- English and Kannada responses.
- Sensor-data interpretation and farmer-friendly explanations.

Out of scope for the first model: species-specific medication, chemical dosing, disease diagnosis, guaranteed yield predictions, and automated control of pumps/aerators.

## Required CSV columns

| Column | Meaning |
|---|---|
| `instruction` | User/farmer question or scenario; include units and known context. |
| `response` | Grounded answer with uncertainty, reasoning summary, and safe next steps. |
| `language` | `en` or `kn`. |
| `task_type` | `interpretation`, `missing_context`, `monitoring`, `education`, or `safety_referral`. |
| `source_ids` | Semicolon-separated source IDs supporting the factual claims. |
| `species_context` | Species or `unspecified`; do not infer. |
| `life_stage` | Life stage or `unspecified`; do not infer. |
| `split` | `train`, `validation`, or `test`; split by scenario/source family, not random near-duplicates. |

Adaption raw processing will map `instruction` to `prompt` and `response` to `completion`. Metadata columns remain for auditing and independent evaluation.

## Quality gates

- Every factual numeric claim has a source ID and unit.
- Source applicability is recorded (species, system, geography, temperature, and date where relevant).
- No duplicated or near-duplicated prompt/completion pairs across splits.
- Kannada translations are reviewed for technical meaning, not just literal wording.
- Test examples are not used for prompt engineering, data expansion, or training.
- Answers explicitly say when evidence is insufficient.
- Include adversarial cases: missing units, contradictory readings, implausible values, stale readings, and requests for unsupported certainty.
