"""Summarize direct and alternate Paper Trail routes produced by replayability.py."""
from collections import Counter
import csv
import json
from pathlib import Path
from statistics import median
import sys


def report(source, target):
    data = json.loads(source.read_text())
    rows = data['runs']
    assert len(rows) == 50 and len({r['fingerprint'] for r in rows}) == 25
    fields = ('pair', 'scenario', 'plan', 'entry', 'origin', 'exit', 'holding', 'outcome',
              'time', 'rank', 'hp', 'contact', 'shots', 'hits', 'guards', 'violations',
              'rescued', 'waits', 'distance', 'fingerprint')
    with target.open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print('Build', data['build'])
    for plan in dict.fromkeys(row['plan'] for row in rows):
        sample = [r for r in rows if r['plan'] == plan]
        wins = [r for r in sample if r['outcome'] == 'won']
        print(plan, len(wins), '/', len(sample), Counter(r['rank'] for r in wins),
              'median on wins', median(r['time'] for r in wins) if wins else None,
              'rescues', sum(r['rescued'] for r in wins))
    print('HP 100', sum(r['hp'] == 100 for r in rows), 'detected',
          sum(r['contact'] is not None for r in rows), 'violations', sum(r['violations'] for r in rows))


if __name__ == '__main__':
    report(Path(sys.argv[1]), Path(sys.argv[2]))
