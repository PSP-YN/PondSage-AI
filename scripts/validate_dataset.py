#!/usr/bin/env python3
"""Validate PondSage instruction/completion data before upload."""
import csv, sys
from pathlib import Path

REQUIRED = ["instruction", "response", "language", "task_type", "source_ids", "species_context", "life_stage", "split"]
ALLOWED_LANG = {"en", "kn"}
ALLOWED_SPLITS = {"train", "validation", "test"}

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/seed_dataset.csv")
if not path.exists():
    raise SystemExit(f"ERROR: file not found: {path}")
with path.open(newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
    if missing:
        raise SystemExit("ERROR: missing columns: " + ", ".join(missing))
    rows = list(reader)
errors, seen = [], set()
if not rows:
    errors.append("dataset contains zero data rows; populate it before upload")
for i, row in enumerate(rows, start=2):
    for col in ("instruction", "response", "language", "task_type", "source_ids", "split"):
        if not (row.get(col) or "").strip(): errors.append(f"row {i}: blank {col}")
    if (row.get("language") or "").strip() not in ALLOWED_LANG: errors.append(f"row {i}: language must be en or kn")
    if (row.get("split") or "").strip() not in ALLOWED_SPLITS: errors.append(f"row {i}: invalid split")
    key = ((row.get("instruction") or "").strip().casefold(), (row.get("response") or "").strip().casefold())
    if key in seen: errors.append(f"row {i}: duplicate instruction/response pair")
    seen.add(key)
    if len((row.get("instruction") or "").strip()) < 12: errors.append(f"row {i}: instruction too short")
    if len((row.get("response") or "").strip()) < 30: errors.append(f"row {i}: response too short")
print(f"Rows: {len(rows)}")
print("Split counts:", {s: sum(r.get("split") == s for r in rows) for s in sorted(ALLOWED_SPLITS)})
print("Language counts:", {s: sum(r.get("language") == s for r in rows) for s in sorted(ALLOWED_LANG)})
if errors:
    print(f"FAILED: {len(errors)} issue(s)")
    for e in errors[:100]: print("-", e)
    raise SystemExit(1)
print("PASS: structural checks only. Source validity and expert review remain mandatory.")
