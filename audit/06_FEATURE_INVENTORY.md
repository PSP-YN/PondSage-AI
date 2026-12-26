# Feature Inventory — PondSage-AI

| Feature | Source evidence | Status | Verification boundary |
|---|---|---|---|
| Responsive web prototype | root index.html, web/index.html | Implemented in repo | Live deployed behavior not rerun |
| English/Kannada interface labels | README and web UI | Implemented in repo | No fluent-speaker validation |
| Numeric plausibility checks | pondsage_core.py | Implemented deterministically | Bounds are input plausibility guards, not species safety thresholds |
| Context collection | species, life stage, units, time/location, calibration | Implemented | Not a validated farm SOP |
| Conflicting-reading flag | deterministic core | Implemented | User-reported boolean; no instrument comparison |
| Symptoms/power-outage referral | deterministic messages | Implemented | No diagnosis or emergency control |
| JSON export / print PDF | README/UI | Implemented in prototype | No cloud history or institutional account |
| Python API | api/analyze.py | Implemented | Small WSGI request/response service; no auth or persisted data |
| Local test server | scripts/server.py | Implemented | Defaults loopback; host parameter can be changed |
| Deterministic safety tests | tests/test_app.py and scripts/evaluate.py | Test assets exist | Not run in this audit |
| FWI RandomForest classifier | artifacts/fwi_classifier, scripts | Research artifact released | Historical label reproduction only; not app-integrated |
| Adaption LLM fine-tuning | docs/reports | Rejected/not done | Enhanced output failed source-label fidelity; no LLM weights |
| Farmer pilot / expert validation | README and startup plan | Not established | No prospective validation |
| Revenue / payment | Not established | Not implemented | No paid farm or renewal |

## Prohibited interpretation
The model cannot diagnose fish health, establish universal water safety, recommend medication/chemicals/dosing, control aeration or trigger interventions. The app itself also avoids universal thresholds and treatment instructions.