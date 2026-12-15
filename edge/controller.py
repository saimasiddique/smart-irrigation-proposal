"""Stateful policy for simulated irrigation. Times in seconds, moisture in %."""
from math import isfinite

def decide(previous, shallow, deep, rain=False):
    if not all(type(v) in (int,float) and 0<=v<=100 and isfinite(v) for v in (shallow,deep)):
        return False,'invalid probe'
    if rain: return False,'rain hold'
    level=(shallow+deep)/2
    if level<=30: return True,'dry soil'
    if level>=45: return False,'adequate moisture'
    return previous,'hysteresis'

class Zone:
    def __init__(self):
        self.active=False
        self.start=self.last=None
        self.lock=False

    def step(self, now, probes=None, rain=False):
        if self.active and now-self.start>=60: self.lock=True
        if probes is not None:
            self.last=now
            wanted,why=decide(self.active,*probes,rain)
            if why=='adequate moisture': self.lock=False
        elif self.last is None or now-self.last>=12:
            wanted,why=False,'stale data'
        else:
            wanted,why=self.active,'waiting'
        if self.lock: wanted,why=False,'runtime lock'
        if wanted and not self.active:self.start=now
        self.active=wanted
        return ('OPEN' if wanted else 'CLOSE'),why
