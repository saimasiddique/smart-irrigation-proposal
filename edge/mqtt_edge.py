"""Isolated lab MQTT adapter. Telemetry is a JSON object with a pair per zone."""
import json, os, time
from controller import Zone

ROOT='smart-irrigation/'
def process(topic, body, zones, now):
    if topic not in [ROOT+'field'+str(i)+'/telemetry' for i in range(1,4)]:return []
    prefix=topic[:-9]
    try: msg=json.loads(body)
    except (ValueError,UnicodeError):msg={}
    if not isinstance(msg,dict): msg={}
    results=[]
    for zone in ['zone-a','zone-b']:
        key=prefix+'cmd/'+zone
        pair=msg.get(zone)
        if not isinstance(pair,list) or len(pair)!=2: pair=[None,None]
        rain=msg.get('rain',False) is not False
        command,reason=zones.setdefault(key,Zone()).step(now,pair,rain)
        results.append((key,command,reason))
    return results

if __name__=='__main__':
    import paho.mqtt.client as mqtt
    zones={}
    client=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,client_id='edge-01')
    def connected(c,u,flags,rc,props):
        if not rc:c.subscribe(ROOT+'+/telemetry')
    def received(c,u,m):
        if m.retain:return
        for topic,command,reason in process(m.topic,m.payload,zones,time.monotonic()):
            c.publish(topic,command,retain=False)
            print(topic,command,reason,flush=True)
    client.on_connect=connected
    client.on_message=received
    client.connect(os.getenv('BROKER','localhost'),1883,20)
    while True:
        if client.loop(timeout=0.5)!=mqtt.MQTT_ERR_SUCCESS:
            raise SystemExit('Broker disconnected. Restart edge after restoring connectivity.')
        for key,z in zones.items():
            if z.active and z.step(time.monotonic())[0]=='CLOSE':client.publish(key,'CLOSE')
