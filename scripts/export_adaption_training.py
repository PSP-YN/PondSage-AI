#!/usr/bin/env python3
"""Export train-only rows and balanced held-out LLM evaluation sets."""
from pathlib import Path
import argparse
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', type=Path, default=Path('data/processed/fwi_instruction_dataset.csv'))
    ap.add_argument('--output', type=Path, default=Path('data/processed'))
    ap.add_argument('--validation-per-class', type=int, default=150)
    ap.add_argument('--test-per-class', type=int, default=200)
    args = ap.parse_args()
    df = pd.read_csv(args.source)
    args.output.mkdir(parents=True, exist_ok=True)
    train = df[df['split'] == 'train'][['instruction', 'response']].rename(columns={'instruction':'prompt','response':'completion'})
    train.to_csv(args.output / 'fwi_adaption_train.csv', index=False)

    def make_eval(split, count, filename):
        subset = df[df['split'] == split].copy()
        subset['gold_label'] = subset['response'].str.extract(r'The source record reports: (in_range|out_of_range)')[0]
        chosen = []
        for label in ['in_range','out_of_range']:
            part = subset[subset['gold_label'] == label]
            if len(part) < count:
                raise SystemExit(f'{split} has only {len(part)} {label} rows; requested {count}.')
            chosen.append(part.sample(n=count, random_state=20261219 + count))
        result = pd.concat(chosen).sample(frac=1, random_state=20261220).reset_index(drop=True)
        result[['instruction','gold_label','response']].rename(columns={'instruction':'prompt','response':'reference_response'}).to_csv(args.output / filename, index=False)
        return {'rows':len(result),'class_counts':result['gold_label'].value_counts().to_dict()}

    validation = make_eval('validation', args.validation_per_class, 'fwi_llm_eval_validation.csv')
    test = make_eval('test', args.test_per_class, 'fwi_llm_eval_test.csv')
    print({'training_rows':len(train),'validation':validation,'test':test,'note':'Validation and test rows are never included in the Adaption training upload.'})

if __name__ == '__main__': main()
