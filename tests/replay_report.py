"""Validate the 25 paired deployments and export a portable report and trial log."""
import csv
from collections import Counter
import json
from pathlib import Path
from statistics import median
import sys

from replayability import PAIRS


def validate(runs):
    expected = [(i*5+j+1, site, name) for i, (plan, sites) in enumerate(PAIRS.items())
                for j, site in enumerate(sites) for name in ('direct', plan)]
    assert [(r['pair'], r['site'], r['plan']) for r in runs] == expected
    for a, b in zip(runs[::2], runs[1::2]):
        for key in ('scenario', 'origin', 'exit', 'holding', 'fingerprint', 'hz'):
            assert a[key] == b[key], (key, a['pair'])
        assert b['entry'] == ('West Transfer' if b['plan'] == 'west' else a['entry'])
    for r in runs:
        assert r['outcome'] in ('won', 'lost', 'stalled', 'cap')
        assert (r['outcome'] == 'won') == bool(r['rank'])
        assert r['outcome'] != 'won' or 0 < r['pickup'] < r['time']
        assert r['outcome'] != 'lost' or r['hp'] == 0
        assert r['heard'] <= r['pings'] and (not r['pings'] or r['tagAt'] is not None)
        assert r['trace'][-1][0] == r['time']
        for (t, x, y), (u, a, b) in zip(r['trace'], r['trace'][1:]):
            assert 0 <= u-t < .55 and (x-a)**2+(y-b)**2 < 160**2


def shared_return(a, b):
    """Symmetric coverage of the return legs, ignoring differences in timing."""
    if not a['rank'] or not b['rank']:
        return None
    def track(r):
        return [(x, y) for t, x, y in r['trace'] if t >= r['pickup']]
    def coverage(first, second):
        return sum(any((x-u)**2 + (y-v)**2 <= 120**2 for u,v in second)
                   for x,y in first) / len(first)
    x,y = track(a), track(b)
    return round(50*(coverage(x,y)+coverage(y,x)),1)


def summarize(runs):
    for label, group in [('All', runs), ('Direct', runs[::2]), ('Variants', runs[1::2])]:
        wins = [r for r in group if r['outcome'] == 'won']
        print(label, Counter(r['outcome'] for r in group), Counter(r['rank'] for r in wins))
        print('Median finish, pickup, return', [round(median(x), 2) for x in (
            [r['time'] for r in wins], [r['pickup'] for r in wins],
            [r['time']-r['pickup'] for r in wins])])
        print({k: sum(bool(r[k]) for r in group) for k in (
            'ghost','lock','contact','tagAt','pings','heard','rainTravel','transfer','inspection',
            'nearSupervisor','rotation','shiftStarted','shift','dock','priority','freightLock',
            'diverted','civilianClose','protected','violations','released','rescued')})
    print('Site count, entries, exits', *[len(set(r[k] for r in runs))
                                          for k in ['origin','entry','exit']])
    print('Chirps, same-tick investigations', sum(r['pings'] for r in runs),
          sum(r['heard'] for r in runs))
    for plan in PAIRS:
        pairs = [(a,b) for a,b in zip(runs[::2],runs[1::2]) if b['plan'] == plan]
        completed = [(a,b) for a,b in pairs if a['rank'] and b['rank'] and
                     (plan != 'west' or a['entry'] != b['entry'])]
        delta = [b['time']-a['time'] for a,b in completed]
        print(plan, 'pairs won',len(completed),'time change',
              round(median(delta),2) if delta else None,'variants',Counter(b['outcome'] for _,b in pairs),
              'shared return %', [shared_return(a,b) for a,b in completed])


def export(data, out):
    runs = data['runs']
    validate(runs)
    summarize(runs)
    for a,b in zip(runs[::2],runs[1::2]):
        a['sharedReturnPct'] = b['sharedReturnPct'] = shared_return(a,b)
    out.mkdir(parents=True, exist_ok=True)
    columns = list(dict.fromkeys(k for r in runs for k in r if k not in ('events','trace','route')))
    with (out / 'runs.csv').open('w',newline='') as stream:
        writer = csv.DictWriter(stream,columns+['route'],extrasaction='ignore',lineterminator='\n')
        writer.writeheader()
        for r in runs:
            writer.writerow(dict(r,route=' > '.join(r['route'])))
    compact = lambda value: json.dumps(value,separators=(',',':'),allow_nan=False)
    (out / 'trials.js').write_text(
        'const build = '+compact(data['build'])+';\nconst port = '+compact(data['port'])+
        ';\nconst trials = [\n'+',\n'.join(compact(r) for r in runs)+'\n];\n')


if __name__ == '__main__':
    export(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
