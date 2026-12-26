# API and Integration Audit — PondSage-AI

## Routes observed in api/analyze.py
- GET / and /index.html serve the root web page.
- GET /api/health and /health return a service health object.
- POST /api/analyze accepts JSON object payload, enforces content length greater than zero and no more than 20KB, then returns deterministic analysis.
- Other paths/methods return 404.

scripts/server.py provides a local ThreadingHTTPServer with GET page/health and POST /api/analyze. Default bind host is 127.0.0.1.

## Integration status
- Public web/app deployment is described as Vercel in README, but current endpoint deployment was not checked.
- FWI research data and classifier artifact are separate research assets.
- Hugging Face/Kaggle releases host research weights; they are not called by the live app.
- Adaption processing output was rejected; no LLM checkpoint exists.
- No fisheries database, sensor gateway, farm ERP or payment integration exists.

## API gaps
- No auth or user/farm tenant context.
- No request-rate limiting or abuse budget visible.
- Exception details are returned in JSON 400; sanitize error messages before public production.
- Validate content type and malformed/large request behavior in tests.
- Add metrics that do not capture sensitive farm payloads.
- No persisted idempotency/history; requests are stateless.