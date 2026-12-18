#!/usr/bin/env python3
"""Offline prediction for the research-only FWI historical range-label model."""
import argparse, json
from pathlib import Path
import joblib
import pandas as pd

FEATURES = ['do_mg_l','ph','turbidity_cm','tan_n_mg_l','tan_as_nh3_mg_l','nh3_mg_l','temperature_c','tds_ppt','collection_year','collection_month','region','measurement_period','species','weather','ammonia_protocol']


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input', type=Path, required=True, help='JSON object with the model feature names.')
    default_model = Path(__file__).resolve().with_name('pondsage_fwi_range_classifier.joblib')
    ap.add_argument('--model', type=Path, default=default_model)
    args = ap.parse_args()
    payload = json.loads(args.input.read_text(encoding='utf-8'))
    if not isinstance(payload, dict):
        raise SystemExit('Input must be a JSON object.')
    row = {key: payload.get(key) for key in FEATURES}
    X = pd.DataFrame([row], columns=FEATURES)
    for key in FEATURES[:10]:
        X[key] = pd.to_numeric(X[key], errors='coerce')
    model = joblib.load(args.model)
    prediction = str(model.predict(X)[0])
    probabilities = model.predict_proba(X)[0]
    result = {
        'predicted_source_label': prediction,
        'probabilities': {str(label): float(prob) for label, prob in zip(model.classes_, probabilities)},
        'scope': "Prediction of FWI's historical programme-specific `Is WQ in range?` label only.",
        'warning': 'Not a fish-health diagnosis, universal water-safety classification, treatment recommendation, or substitute for current measurements and qualified fisheries advice.',
    }
    print(json.dumps(result, indent=2))

if __name__ == '__main__': main()
