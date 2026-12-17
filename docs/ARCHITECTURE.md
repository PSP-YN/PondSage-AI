# Architecture

```text
Farmer / field operator
        |
        v
Responsive web form (HTML / CSS / JavaScript)
        |
        | JSON POST /api/analyze
        v
Python decision-support API
  - numeric input validation
  - missing-context checks
  - conflict / sensor-quality flags
  - safe next-step checklist
  - explicit limitations
        |
        v
Structured JSON assessment -> browser display / JSON export / print PDF

Adaption workflow (separate, not yet connected to live app)
  source review -> dataset generation -> dataset review -> estimate
  -> Adaptive Data -> frozen base benchmark -> AutoScientist
  -> held-out evaluation -> model card / release
```

The current frontend/backend is deterministic. Adaption is a separate experimental model-development pipeline; no generated model is wired into the application yet.
