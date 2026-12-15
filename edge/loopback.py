"""Self-contained MQTT 3.1.1 subset test fixture. Loopback only, QoS 0.
No persistent sessions, authentication, wildcard subscriptions or retained data.
Use Mosquitto for the actual deployment lab.
"""
import asyncio as io
import json
import struct
import time
from mqtt_edge import process, ROOT
from replay import replay

def word(n):
    return struct.pack('!H',n)

def string(value):
    b=value.encode()
    return word(len(b))+b

def split(body):
    n=int.from_bytes(body[:2],'big')
    return body[2:2+n].decode(),body[2+n:]

def packet(kind,body):
    n=len(body)
    header=bytearray([kind])
    while True:
        n,x=divmod(n,128)
        header.append(x+(128 if n else 0))
        if not n:return bytes(header)+body

async def read(r):
    kind=(await r.readexactly(1))[0]
    n=0
    for shift in (0,7,14,21):
        b=(await r.readexactly(1))[0]
        n+=(b&127)<<shift
        if n>4096:raise ValueError('fixture payload too large')
        if b<128:return kind,await r.readexactly(n)
    raise ValueError('invalid packet')

class Fixture:
    def __init__(self):
        self.sub={}
    async def serve(self,r,w):
        try:
            k,b=await read(r)
            if k!=16 or not b.startswith(string('MQTT')+bytes([4,2])):return
            w.write(packet(32,bytes(2)))
            while True:
                k,b=await read(r)
                if k==130:
                    topic,q=split(b[2:])
                    if q!=bytes(1):return
                    self.sub.setdefault(topic,set()).add(w)
                    w.write(packet(144,b[:2]+q))
                elif k==48:
                    topic,_=split(b)
                    for dest in self.sub.get(topic,()):
                        dest.write(packet(k,b))
                        await dest.drain()
                else:return
                await w.drain()
        except (io.IncompleteReadError,ConnectionError,ValueError):pass
        finally:
            for hosts in self.sub.values():hosts.discard(w)
            w.close()

class Peer:
    async def start(self,port,name,topics):
        self.r,self.w=await io.open_connection('127.0.0.1',port)
        self.w.write(packet(16,string('MQTT')+bytes([4,2,0,30])+string(name)))
        if await read(self.r)!=(32,bytes(2)):raise ValueError('CONNACK')
        for i,topic in enumerate(topics,1):
            self.w.write(packet(130,word(i)+string(topic)+bytes(1)))
            if await read(self.r)!=(144,word(i)+bytes(1)):raise ValueError('SUBACK')
        return self
    def publish(self,topic,body):
        self.w.write(packet(48,string(topic)+body.encode()))
    async def receive(self):
        k,b=await read(self.r)
        if k!=48:raise ValueError('expected PUBLISH')
        t,data=split(b)
        return t,data.decode()

async def run():
    fields=[ROOT+f'field{i}/' for i in (1,2,3)]
    broker=Fixture()
    server=await io.start_server(broker.serve,'127.0.0.1',0)
    peers=[]
    async with server:
        port=server.sockets[0].getsockname()[1]
        async def connect(name,topics):
            client=await Peer().start(port,name,topics)
            peers.append(client)
            return client
        try:
            edge=await connect('edge',[f+'telemetry' for f in fields])
            devices=[await connect('esp'+str(i),[f+'cmd/zone-'+z for z in 'ab']) for i,f in enumerate(fields)]
            data=list(replay())
            zones={}
            for rain in (False,True):
                for i,(f,device) in enumerate(zip(fields,devices)):
                    samples=data[2*i:2*i+2]
                    msg={'zone-'+z:[s[1]]*2 for z,s in zip('ab',samples)}
                    msg['rain']=rain
                    device.publish(f+'telemetry',json.dumps(msg))
                    topic,body=await edge.receive()
                    assert topic==f+'telemetry'
                    for key,cmd,reason in process(topic,body,zones,time.monotonic()):
                        edge.publish(key,cmd)
                    for z,s in zip('ab',samples):
                        key,cmd=await device.receive()
                        expected='OPEN' if not rain and s[3]=='OPEN' else 'CLOSE'
                        assert (key,cmd)==(f+'cmd/zone-'+z,expected)
                        print('rain' if rain else 'dry-run',key,cmd)
            print('PASS: 3 field clients, 1 edge client, 6 telemetry messages, 12 verified commands')
        finally:
            for peer in peers:peer.w.close()
            await io.gather(*(p.w.wait_closed() for p in peers))

async def main():
    await io.wait_for(run(),10)

if __name__=='__main__':io.run(main())
