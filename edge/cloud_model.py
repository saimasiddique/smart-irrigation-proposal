"""Optional offline model of cloud decisions and edge validation.
Not deployed to AWS. Inputs and timestamps come from the simulation clock.
"""
from controller import decide
def recommend(zone,seq,now,probes,was_open,rain=False):
    valid,why=decide(was_open,*probes,rain)
    action='WAIT' if why=='hysteresis' else ('OPEN' if valid else 'CLOSE')
    return dict(zone=zone,seq=seq,action=action,expires=now+5)

class Gateway:
    def __init__(self,zone):
        from controller import Zone
        self.zone=zone
        self.controller=Zone()
        self.seq=-1
    def route(self,seq,now,probes,decision=None,rain=False):
        if seq<=self.seq:
            self.controller.active=False
            return 'CLOSE','duplicate telemetry'
        self.seq=seq
        if decision is None:
            result,_=self.controller.step(now,probes,rain)
            return result,'local fallback'
        d=decision
        if not (isinstance(d,dict) and d.get('zone')==self.zone and d.get('seq')==seq
                and type(d.get('expires')) in (int,float) and now<d['expires']<=now+5
                and d.get('action') in ('OPEN','CLOSE','WAIT')):
            self.controller.active=False
            return 'CLOSE','rejected decision'
        if d['action']=='CLOSE' or (d['action']=='WAIT' and not self.controller.active):
            self.controller.active=False
            return 'CLOSE','cloud hold'
        command,why=self.controller.step(now,probes,rain)
        return command,'validated: '+why
