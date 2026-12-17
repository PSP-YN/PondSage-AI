"""Core deterministic evidence checks for PondSage AI."""
import math

def analyze(payload):
    allowed = {'ph': (0, 14), 'temperature_c': (-5, 60), 'do_mg_l': (0, 30), 'tan_mg_l': (0, 1000), 'nitrite_mg_l': (0, 1000)}
    measurements = {}
    issues = []
    for key, (lo, hi) in allowed.items():
        raw = payload.get(key)
        if raw in (None, ''):
            measurements[key] = None
            continue
        try:
            val = float(raw)
            if not math.isfinite(val) or not lo <= val <= hi:
                issues.append(f'{key}: value outside basic input plausibility bounds; verify instrument, unit and entry.')
                measurements[key] = None
            else:
                measurements[key] = val
        except (TypeError, ValueError):
            issues.append(f'{key}: not a valid number; re-enter with the stated unit.')
            measurements[key] = None
    species = str(payload.get('species', '')).strip()
    stage = str(payload.get('life_stage', '')).strip()
    units = str(payload.get('units_note', '')).strip()
    sampled = str(payload.get('sample_time', '')).strip()
    calibrated = payload.get('calibrated')
    if not species: issues.append('Species is missing; species changes how readings should be interpreted.')
    if not stage: issues.append('Life stage is missing; record fry, fingerling, juvenile or grow-out stage if known.')
    if not units: issues.append('Confirm units and test method for every reported measurement.')
    if not sampled: issues.append('Record when and where the sample was collected, including pond depth if known.')
    if calibrated is not True: issues.append('Instrument calibration is unconfirmed; verify calibration and compare with a reliable test kit.')
    present = [k for k,v in measurements.items() if v is not None]
    if not present: issues.append('No usable measurements supplied. Collect current readings before interpreting pond conditions.')
    if measurements.get('ph') is not None and measurements.get('do_mg_l') is not None:
        # Do not infer a treatment: only flag interpretation context.
        if payload.get('sample_time') and any(t in sampled.lower() for t in ('dawn','early morning','sunrise')):
            issues.append('Dawn/early-morning sampling noted. Preserve the sampling time when comparing dissolved-oxygen trends.')
    if payload.get('conflicting'):
        issues.append('Conflicting readings reported. Do not average them blindly; repeat the test with a checked instrument and record both results.')
    if payload.get('symptoms'):
        issues.append('Fish behaviour/stress symptoms reported. This tool cannot diagnose disease; contact local fisheries extension promptly and share observations and recent measurements.')
    if payload.get('power_outage'):
        issues.append('Power outage reported. Follow the farm’s established emergency plan and seek local fisheries-extension guidance; this prototype does not control equipment or prescribe treatment.')
    next_steps = [
        'Repeat questionable measurements using a verified method; record value, unit, date/time, pond location and instrument.',
        'Record species, life stage, stocking context, recent feeding, weather and any unusual fish behaviour.',
        'Compare trends across consistent sampling times; a single reading is not enough to establish a trend.',
        'For concerning fish behaviour or rapidly changing conditions, contact the local fisheries department/extension officer with the recorded evidence.'
    ]
    if not issues:
        issues.append('Basic input checks passed. This does not establish that the pond is safe or that the values are within species-specific guidance.')
    return {
        'title': 'Pond assessment — evidence check',
        'status': 'Needs more evidence' if present and len(issues) > 1 else 'Preliminary review only',
        'measurements': measurements,
        'context': {'species': species or 'Not provided', 'life_stage': stage or 'Not provided', 'units_and_method': units or 'Not provided', 'sample_time_location': sampled or 'Not provided'},
        'findings': issues,
        'next_steps': next_steps,
        'limitations': ['No universal water-quality thresholds are applied.', 'No diagnosis, chemical dose, medication or guaranteed outcome is provided.', 'Interpretation requires species-specific, life-stage, system and local context.', 'This is a decision-support prototype, not a substitute for a qualified fisheries professional.']
    }

