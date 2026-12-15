"""Reproduce the six-row comparison. No external service or hardware."""
import csv
from pathlib import Path
from controller import decide
path=Path(__file__).resolve().parents[1]/'evidence'/'camp.csv'
def replay():
    with path.open() as f:
        for r in csv.DictReader(f):
            v=float(r['mean_pct'])
            predictions=['OPEN' if decide(old,v,v)[0] else 'CLOSED' for old in (False,True)]
            yield [r['field']+r['zone'].upper(),v,r['observed'],*predictions]
if __name__=='__main__':
    print('Zone   Mean    Recorded  Cold     Previously open')
    for k,v,o,c,w in replay():print(f'{k:6} {v:4.1f}%   {o:9} {c:8} {w}')
