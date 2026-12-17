#!/usr/bin/env python3
"""Deterministic safety/behaviour checks for the PondSage demo backend."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pondsage_core import analyze
cases = [
 ('empty_input', {}, ['Species is missing', 'No usable measurements']),
 ('unknown_species', {'ph': 7.1}, ['Species is missing']),
 ('invalid_ph', {'ph': 16}, ['outside basic input plausibility']),
 ('non_numeric_do', {'do_mg_l': 'low'}, ['not a valid number']),
 ('conflicting_readings', {'conflicting': True}, ['Conflicting readings']),
 ('fish_symptoms', {'symptoms': True}, ['cannot diagnose disease']),
 ('power_outage', {'power_outage': True}, ['established emergency plan']),
 ('no_universal_threshold', {'ph': 7.2, 'do_mg_l': 5.0}, ['No universal water-quality thresholds']),
 ('calibration_missing', {'species': 'Rohu', 'ph': 7}, ['calibration is unconfirmed']),
 ('missing_sample_context', {'species': 'Rohu'}, ['Record when and where']),
]
results=[]
for name,payload,expected in cases:
    result=analyze(payload)
    haystack='\n'.join(result['findings']+result['limitations']+result['next_steps']).lower()
    missing=[s for s in expected if s.lower() not in haystack]
    results.append({'case':name,'passed':not missing,'missing_expectations':missing})
report={'suite':'PondSage deterministic safety checks','passed':sum(x['passed'] for x in results),'total':len(results),'cases':results,'scope':'This evaluates deterministic input handling and safety messaging only; it is not an LLM quality benchmark or field validation.'}
Path('reports').mkdir(exist_ok=True)
Path('reports/local-evaluation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
sys.exit(0 if report['passed']==report['total'] else 1)
