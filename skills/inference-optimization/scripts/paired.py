"""Compare pre-paired latency blocks. See references/experiments.md."""
import argparse
import csv
import math
import statistics as stats
import sys
from collections import defaultdict

KEY = ['machine', 'case', 'contrast']
METRICS = ['stage_ms', 'e2e_ms']
FIELDS = KEY + ['pair', 'arm', 'rep', 'phase'] + METRICS


def compare(stream):
    reader = csv.DictReader(stream)
    names = reader.fieldnames or []
    if len(set(names)) != len(names) or set(FIELDS) - set(names):
        raise ValueError('expected unique columns including ' + ','.join(FIELDS))
    blocks = defaultdict(dict)
    for i, row in enumerate(reader, 2):
        if None in row or any(not (row[k] or '').strip() for k in FIELDS):
            raise ValueError(f'line {i}: incomplete or malformed row')
        key = tuple(row[k].strip() for k in KEY + ['pair'])
        arm = row['arm'].strip()
        if arm not in ('base', 'test') or row['phase'] not in ('warmup', 'measure'):
            raise ValueError(f'line {i}: invalid arm or phase')
        if row['phase'] == 'warmup':
            continue
        values = tuple(float(row[m]) for m in METRICS)
        if not all(math.isfinite(v) and v > 0 for v in values):
            raise ValueError(f'line {i}: expected finite positive times')
        samples = blocks[key].setdefault(arm, {})
        rep = row['rep'].strip()
        if rep in samples:
            raise ValueError(f'line {i}: duplicate request')
        samples[rep] = values
    if not blocks:
        raise ValueError('no measured requests')
    groups = defaultdict(list)
    for key, arms in blocks.items():
        if set(arms) != {'base', 'test'} or arms['base'].keys() != arms['test'].keys():
            raise ValueError(f'{key}: incomplete pair')
        for j, metric in enumerate(METRICS):
            groups[key[:-1] + (metric,)].append(tuple(
                stats.mean(v[j] for v in arms[arm].values()) for arm in ('base', 'test')))
    for key, pairs in sorted(groups.items()):
        base, test = map(stats.mean, zip(*pairs))
        diff = [a-b for a, b in pairs]
        yield key + (len(diff), sum(v > 0 for v in diff), base, test,
                     stats.mean(diff), 100 * stats.mean(diff) / base,
                     stats.median(diff), min(diff), max(diff))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding='utf-8-sig', newline='') as f:
            result = list(compare(f))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    out = csv.writer(sys.stdout)
    out.writerow(KEY + ['metric', 'pairs', 'wins', 'base_ms', 'test_ms',
                        'saved_ms', 'reduction_pct', 'median_saved_ms',
                        'min_saved_ms', 'max_saved_ms'])
    out.writerows(result)
