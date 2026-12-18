#!/usr/bin/env python3
"""Train and evaluate a narrow classifier for FWI's historical range flag."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, classification_report, confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC = ['do_mg_l','ph','turbidity_cm','tan_n_mg_l','tan_as_nh3_mg_l','nh3_mg_l','temperature_c','tds_ppt','collection_year','collection_month']
CATEGORICAL = ['region','measurement_period','species','weather','ammonia_protocol']
FEATURES = NUMERIC + CATEGORICAL
LABELS = ['in_range','out_of_range']


def make_preprocessor(numeric_features, categorical_features):
    transformers = []
    if numeric_features:
        numeric = Pipeline([('imputer', SimpleImputer(strategy='median', add_indicator=True)), ('scale', StandardScaler())])
        transformers.append(('numeric', numeric, numeric_features))
    if categorical_features:
        categorical = Pipeline([('imputer', SimpleImputer(strategy='most_frequent')), ('onehot', OneHotEncoder(handle_unknown='ignore'))])
        transformers.append(('categorical', categorical, categorical_features))
    return ColumnTransformer(transformers)


def score(model, X, y):
    pred = model.predict(X)
    result = {
        'rows': int(len(y)),
        'accuracy': float(accuracy_score(y, pred)),
        'balanced_accuracy': float(balanced_accuracy_score(y, pred)),
        'macro_f1': float(f1_score(y, pred, average='macro', zero_division=0)),
        'macro_precision': float(precision_score(y, pred, average='macro', zero_division=0)),
        'macro_recall': float(recall_score(y, pred, average='macro', zero_division=0)),
        'confusion_matrix_labels_in_range_out_of_range': confusion_matrix(y, pred, labels=LABELS).tolist(),
        'classification_report': classification_report(y, pred, labels=LABELS, output_dict=True, zero_division=0),
    }
    if hasattr(model, 'predict_proba'):
        try:
            result['roc_auc'] = float(roc_auc_score((y == 'out_of_range').astype(int), model.predict_proba(X)[:, list(model.classes_).index('out_of_range')]))
        except Exception:
            result['roc_auc'] = None
    return result


def make_models(numeric_features, categorical_features):
    preprocessor = make_preprocessor(numeric_features, categorical_features)
    return {
        'majority_baseline': Pipeline([('preprocess', preprocessor), ('model', DummyClassifier(strategy='most_frequent'))]),
        'logistic_regression': Pipeline([('preprocess', preprocessor), ('model', LogisticRegression(max_iter=1500, class_weight='balanced', random_state=42))]),
        'random_forest': Pipeline([('preprocess', preprocessor), ('model', RandomForestClassifier(n_estimators=350, max_depth=18, min_samples_leaf=3, max_features='sqrt', class_weight='balanced_subsample', n_jobs=1, random_state=42))]),
        'extra_trees': Pipeline([('preprocess', preprocessor), ('model', ExtraTreesClassifier(n_estimators=350, max_depth=18, min_samples_leaf=3, max_features='sqrt', class_weight='balanced', n_jobs=1, random_state=42))]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', type=Path, default=Path('data/processed/fwi_field_records.csv'))
    ap.add_argument('--output', type=Path, default=Path('artifacts/fwi_classifier'))
    args = ap.parse_args()
    df = pd.read_csv(args.data)
    if set(df['split'].unique()) != {'train','validation','test'}:
        raise SystemExit('Expected train/validation/test splits.')
    X = df[FEATURES]
    y = df['label_fwi_in_range'].astype(str)
    train = df['split'].eq('train')
    val = df['split'].eq('validation')
    test = df['split'].eq('test')
    if min(y[train].value_counts().reindex(LABELS, fill_value=0)) == 0 or min(y[val].value_counts().reindex(LABELS, fill_value=0)) == 0 or min(y[test].value_counts().reindex(LABELS, fill_value=0)) == 0:
        raise SystemExit('At least one split lacks a class; do not train on this split.')

    numeric_features = [c for c in NUMERIC if X.loc[train, c].notna().any()]
    categorical_features = [c for c in CATEGORICAL if X.loc[train, c].notna().any()]
    models = make_models(numeric_features, categorical_features)
    validation = {}
    for name, model in models.items():
        model.fit(X[train], y[train])
        validation[name] = score(model, X[val], y[val])
        print(f"{name}: validation macro-F1={validation[name]['macro_f1']:.4f}, balanced-accuracy={validation[name]['balanced_accuracy']:.4f}")
    selected_name = max(validation, key=lambda n: validation[n]['macro_f1'])
    selected = make_models(numeric_features, categorical_features)[selected_name]
    fit_mask = train | val
    selected.fit(X[fit_mask], y[fit_mask])
    test_metrics = score(selected, X[test], y[test])

    # Compare every candidate on the untouched pond-group test split.
    test_comparison = {}
    for name in models:
        candidate = make_models(numeric_features, categorical_features)[name]
        candidate.fit(X[fit_mask], y[fit_mask])
        test_comparison[name] = score(candidate, X[test], y[test])

    # Separate temporal-shift check: older observations train, 2025+ observations test.
    # Ponds may appear in both here; this measures forward-in-time drift, not unseen-pond generalization.
    older = df['collection_year'] <= 2024
    newer = df['collection_year'] >= 2025
    temporal = None
    if older.sum() and newer.sum() and y[older].nunique() == 2 and y[newer].nunique() == 2:
        temporal_numeric = [c for c in NUMERIC if X.loc[older, c].notna().any()]
        temporal_categorical = [c for c in CATEGORICAL if X.loc[older, c].notna().any()]
        temporal_model = make_models(temporal_numeric, temporal_categorical)[selected_name]
        temporal_model.fit(X.loc[older, temporal_numeric + temporal_categorical], y[older])
        temporal = score(temporal_model, X.loc[newer, temporal_numeric + temporal_categorical], y[newer])
        temporal['features_available_in_older_training_period'] = temporal_numeric + temporal_categorical
        temporal['features_missing_entirely_in_older_training_period'] = [c for c in FEATURES if c not in temporal_numeric + temporal_categorical]
        temporal['train_rows_through_2024'] = int(older.sum())
        temporal['test_rows_2025_onward'] = int(newer.sum())
        temporal['pond_overlap_possible'] = True

    args.output.mkdir(parents=True, exist_ok=True)
    joblib.dump(selected, args.output / 'pondsage_fwi_range_classifier.joblib', compress=3)
    metrics = {
        'task': "Predict FWI's historical `Is WQ in range?` source label from the recorded measurements.",
        'selected_model': selected_name,
        'selection_metric': 'validation macro-F1',
        'validation_results': validation,
        'test_comparison_all_candidates': test_comparison,
        'held_out_test': test_metrics,
        'macro_f1_improvement_over_majority_baseline': float(test_metrics['macro_f1'] - test_comparison['majority_baseline']['macro_f1']),
        'temporal_holdout': temporal,
        'split_rows': {s: int((df['split'] == s).sum()) for s in ['train','validation','test']},
        'class_counts': {s: {k: int(v) for k,v in df.loc[df['split']==s,'label_fwi_in_range'].value_counts().to_dict().items()} for s in ['train','validation','test']},
        'features': numeric_features + categorical_features,
        'features_excluded_because_no_training_values': [c for c in FEATURES if c not in numeric_features + categorical_features],
        'excluded_leakage_fields': ['Parameters out of range', 'Is follow up', 'Corrective actions', 'Corrective action amounts', 'Water quality improved after corrective actions', 'Have fish been helped', 'Pond status', 'pond_id'],
        'interpretation_limit': 'This predicts a historical programme-specific flag only. It does not predict fish health, mortality, safe water, or treatment response.',
        'reproducibility': {'random_state': 42, 'n_jobs': 1, 'pond_group_split': True},
    }
    (args.output / 'evaluation.json').write_text(json.dumps(metrics, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'selected_model': selected_name, 'held_out_test': test_metrics, 'test_comparison': test_comparison, 'temporal_holdout': temporal, 'artifact': str(args.output / 'pondsage_fwi_range_classifier.joblib')}, indent=2))

if __name__ == '__main__':
    main()
