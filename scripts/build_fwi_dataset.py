#!/usr/bin/env python3
"""Create a privacy-minimized, pond-group-split dataset from FWI's CC-BY farm data.

The target is only FWI's historical `Is WQ in range?` field. It is not a
universal water-safety label or a fish-health outcome.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

NUMERIC_MAP = {
    'DO (mg/L)': 'do_mg_l',
    'pH': 'ph',
    'Turbidity (in cm)': 'turbidity_cm',
    'Ammonia—TAN (NH3-N) (mg/L)': 'tan_n_mg_l',
    'Ammonia—TAN (NH3) (mg/L)': 'tan_as_nh3_mg_l',
    'Ammonia—NH3 (mg/L)': 'nh3_mg_l',
    'Temp (in °C)': 'temperature_c',
    'TDS (ppt)': 'tds_ppt',
}
NUMERIC_FEATURES = list(NUMERIC_MAP.values())
CATEGORICAL_FEATURES = ['region', 'measurement_period', 'species', 'weather', 'ammonia_protocol']
FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES + ['collection_year', 'collection_month']
SOURCE_ID = 'FWI_ARA_FARM_DATA_2026'


def build(source: Path, output: Path) -> dict:
    raw = pd.read_csv(source, dtype=str, keep_default_na=False)
    required = ['pond_id', 'region', 'Date of data collection', 'Type', 'Is WQ in range?'] + list(NUMERIC_MAP)
    missing = [c for c in required if c not in raw.columns]
    if missing:
        raise ValueError(f'Missing required source columns: {missing}')

    df = pd.DataFrame()
    df['_pond_group'] = raw['pond_id'].astype(str).str.strip()
    df['_date'] = pd.to_datetime(raw['Date of data collection'], format='%m/%d/%Y', errors='coerce')
    df['region'] = raw['region'].astype(str).str.strip().replace('', 'Unknown')
    df['measurement_period'] = raw['Type'].astype(str).str.strip().replace('', 'Unknown')
    df['species'] = raw.get('Species', pd.Series([''] * len(raw))).astype(str).str.strip().replace('', 'Unspecified')
    df['weather'] = raw.get('Weather', pd.Series([''] * len(raw))).astype(str).str.strip().replace('', 'Unrecorded')
    for source_col, target_col in NUMERIC_MAP.items():
        df[target_col] = pd.to_numeric(raw[source_col].replace({'': None, 'NA': None, 'N/A': None}), errors='coerce')

    # Main release must not contain the separately retracted Nellore period.
    cutoff = pd.Timestamp('2024-11-01')
    retracted_in_main = (df['region'].str.casefold() == 'nellore') & (df['_date'] >= cutoff)
    retracted_count = int(retracted_in_main.sum())
    if retracted_count:
        raise ValueError(f'Source main file contains {retracted_count} Nellore rows in the retracted period; stop and investigate.')

    label_map = {'yes': 'in_range', 'no': 'out_of_range'}
    df['label_fwi_in_range'] = raw['Is WQ in range?'].astype(str).str.strip().str.casefold().map(label_map)
    before = len(df)
    df = df[df['_date'].notna() & df['_pond_group'].ne('') & df['label_fwi_in_range'].notna()].copy()
    df['collection_year'] = df['_date'].dt.year.astype(int)
    df['collection_month'] = df['_date'].dt.month.astype(int)
    df['ammonia_protocol'] = 'not_recorded'
    df.loc[df['tan_n_mg_l'].notna(), 'ammonia_protocol'] = 'TAN_as_N'
    df.loc[df['tan_as_nh3_mg_l'].notna(), 'ammonia_protocol'] = 'TAN_as_NH3'
    df.loc[df['nh3_mg_l'].notna(), 'ammonia_protocol'] = 'unionized_NH3'
    both = df['tan_as_nh3_mg_l'].notna() & df['nh3_mg_l'].notna()
    df.loc[both, 'ammonia_protocol'] = 'NH3_and_TAN_as_NH3'

    has_measurement = df[NUMERIC_FEATURES].notna().any(axis=1)
    no_measurement_count = int((~has_measurement).sum())
    df = df[has_measurement].copy()

    # Remove exact duplicate source records, retaining distinct readings on the same visit.
    dedupe_cols = ['_pond_group', '_date', 'measurement_period'] + NUMERIC_FEATURES + ['label_fwi_in_range']
    before_dedupe = len(df)
    df = df.drop_duplicates(subset=dedupe_cols, keep='first').copy()
    duplicates_removed = before_dedupe - len(df)

    if df['_pond_group'].nunique() < 10:
        raise ValueError('Too few pond groups for a meaningful grouped split.')

    # 64/16/20 split, with pond IDs kept only in-memory for grouping and never exported.
    y = df['label_fwi_in_range']
    groups = df['_pond_group']
    first = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=20261219)
    trainval_idx, test_idx = next(first.split(df, y, groups))
    trainval = df.iloc[trainval_idx]
    second = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=20261220)
    train_rel, val_rel = next(second.split(trainval, trainval['label_fwi_in_range'], trainval['_pond_group']))
    split = pd.Series(index=df.index, dtype='object')
    split.iloc[trainval_idx[train_rel]] = 'train'
    split.iloc[trainval_idx[val_rel]] = 'validation'
    split.iloc[test_idx] = 'test'
    df['split'] = split

    # Model-ready table: no pond IDs, staff names, free-text notes, corrective actions,
    # farmer names, or post-outcome fields are exported.
    model_df = df[FEATURES + ['label_fwi_in_range', 'split']].copy()
    output.mkdir(parents=True, exist_ok=True)
    model_path = output / 'fwi_field_records.csv'
    model_df.to_csv(model_path, index=False)

    # Adaption-ready instruction pairs derived only from measured values and the source label.
    rows = []
    for _, row in df.iterrows():
        measured = []
        units = {
            'do_mg_l': 'mg/L', 'ph': 'pH', 'turbidity_cm': 'cm Secchi depth',
            'tan_n_mg_l': 'mg/L TAN-N', 'tan_as_nh3_mg_l': 'mg/L TAN as NH3',
            'nh3_mg_l': 'mg/L unionized NH3', 'temperature_c': '°C', 'tds_ppt': 'ppt TDS',
        }
        for feature in NUMERIC_FEATURES:
            value = row[feature]
            if pd.notna(value):
                measured.append(f"{feature}={float(value):g} {units[feature]}")
        prompt = (
            'Interpret this historical field-monitoring record. '
            f"Region: {row['region']}. Collection period: {int(row['collection_year'])}-{int(row['collection_month']):02d}. "
            f"Visit period: {row['measurement_period']}. Species: {row['species']}. "
            f"Ammonia measurement protocol recorded: {row['ammonia_protocol']}. "
            'Measurements: ' + '; '.join(measured) + '. '
            "What status did the source dataset record for 'Is WQ in range?'"
        )
        status = 'in_range' if row['label_fwi_in_range'] == 'in_range' else 'out_of_range'
        completion = (
            f"The source record reports: {status}. This is the historical classification recorded by the "
            "Fish Welfare Initiative's ARA monitoring programme under its own protocols and criteria. "
            "It is not a universal water-safety threshold, fish-health diagnosis, or treatment recommendation. "
            "Do not infer a cause or prescribe an intervention from this label alone. Verify current measurements, "
            "units, sampling time, instrument/method, and applicable guidance with a qualified fisheries professional."
        )
        rows.append({
            'instruction': prompt,
            'response': completion,
            'language': 'en',
            'task_type': 'historical_record_label_interpretation',
            'source_ids': SOURCE_ID,
            'species_context': row['species'],
            'life_stage': 'unspecified',
            'split': row['split'],
        })
    instruction_df = pd.DataFrame(rows).drop_duplicates(subset=['instruction', 'response'])
    instruction_path = output / 'fwi_instruction_dataset.csv'
    instruction_df.to_csv(instruction_path, index=False)

    # Verify no pond group crosses splits before discarding the in-memory group IDs.
    group_split_counts = df.groupby('_pond_group')['split'].nunique()
    if int(group_split_counts.max()) != 1:
        raise AssertionError('Pond group leakage detected across splits.')
    report = {
        'source': 'Fish Welfare Initiative, FWI Farm Data — India (June 2021–August 2026)',
        'source_commit': '2013b52dfd7f04f54410c813c1fe64f76ec04a3c',
        'license': 'CC BY 4.0',
        'source_rows': int(len(raw)),
        'rows_after_date_label_filter': int(before),
        'rows_without_any_measurement_excluded': no_measurement_count,
        'exact_duplicate_records_removed': int(duplicates_removed),
        'retracted_nellore_rows_found_in_main_file': retracted_count,
        'final_records': int(len(df)),
        'unique_pond_groups': int(df['_pond_group'].nunique()),
        'split_rows': {k: int(v) for k, v in df['split'].value_counts().to_dict().items()},
        'split_pond_groups': {k: int(df.loc[df['split'] == k, '_pond_group'].nunique()) for k in ['train', 'validation', 'test']},
        'class_counts': {k: int(v) for k, v in df['label_fwi_in_range'].value_counts().to_dict().items()},
        'instruction_rows': int(len(instruction_df)),
        'instruction_split_rows': {k: int(v) for k, v in instruction_df['split'].value_counts().to_dict().items()},
        'features': FEATURES,
        'excluded_fields': ['pond_id from model input and exports', 'Observer', 'free-text notes', 'corrective actions and dosages', 'post-action outcomes', 'Parameters out of range', 'Is follow up', 'Pond status'],
        'target_definition': "Predict the source programme's recorded `Is WQ in range?` label only; not fish health or universal water safety.",
        'caveats': [
            'The source contains repeated pond measurements; splits are grouped by anonymized pond ID.',
            'Ammonia measurement protocols changed over time; separate raw measurement columns are retained without conversion.',
            'The source label reflects programme-specific historical criteria and may change over time.',
            'The separately published retracted Nellore CSV is not read by this script; the main file is checked for the retracted period.',
            'This derived dataset requires human aquaculture review before it is used to provide operational advice.'
        ],
        'outputs': [str(model_path), str(instruction_path)],
    }
    (output / 'preprocessing_report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', type=Path, required=True, help='Path to FWI data/water_quality.csv from the CC-BY-4.0 repository clone.')
    ap.add_argument('--output', type=Path, default=Path('data/processed'))
    args = ap.parse_args()
    report = build(args.source, args.output)
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
