"""Publish three simulated fields and observe the returned commands."""
import json, time, os
import paho.mqtt.client as mqtt
client=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,client_id='field-demo')
def ready(c,u,flags,rc,props):
    c.subscribe('smart-irrigation/+/cmd/+')
def log(c,u,m):print(m.topic,m.payload.decode(),flush=True)
client.on_connect=ready
client.on_message=log
client.connect(os.getenv('BROKER','localhost'))
client.loop_start()
while True:
    for n in (1,2,3):
        t=int(time.monotonic()/15)%3
        p=(25,36,55)[(t+n-1)%3]
        client.publish(f'smart-irrigation/field{n}/telemetry',json.dumps({'zone-a':[p-2,p+2],'zone-b':[66,67]}))
    time.sleep(3)
