#!/usr/bin/env python3
"""Estimate Adaptive Data cost for an existing dataset. Never starts a paid run."""
import argparse, os
from pathlib import Path
from adaption import Adaption

# Read a project-local .env without adding a dotenv dependency.
env_file = Path(__file__).resolve().parents[1] / ".env"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("\"'"))

p = argparse.ArgumentParser()
p.add_argument("dataset_id", help="Existing Adaption dataset ID")
p.add_argument("--max-rows", type=int, default=2000)
a = p.parse_args()
key = os.environ.get("ADAPTION_API_KEY")
if not key: raise SystemExit("Missing ADAPTION_API_KEY. Add it to the local .env file; do not paste it into chat.")
client = Adaption(api_key=key)
status = client.datasets.get_status(a.dataset_id)
print("Dataset status:", status.status, "rows:", status.row_count)
if status.status != "succeeded" and status.row_count is None:
    raise SystemExit("Dataset ingestion is not complete; no estimate requested.")
quote = client.datasets.adapt(
    a.dataset_id,
    column_mapping={"prompt": "instruction", "completion": "response"},
    job_specification={"max_rows": a.max_rows},
    estimate=True,
)
print("ESTIMATE ONLY — no adaptation run was launched.")
print("Estimated credits:", quote.estimated_credits_consumed)
print("Estimate response:", quote)
