import unittest
from mqtt_edge import process
from controller import Zone,decide
class Tests(unittest.TestCase):
    def test_band(self):
        z=Zone()
        self.assertEqual([z.step(i,[v,v])[0] for i,v in enumerate([35,30,36,45,36])],['CLOSE','OPEN','OPEN','CLOSE','CLOSE'])
    def test_bad(self):
        for v in [-1,101,None,True,float('nan'),'22',10**400]:
            self.assertFalse(decide(True,v,25)[0])
    def test_time(self):
        z=Zone()
        z.step(0,[24,26])
        self.assertEqual(z.step(12)[1],'stale data')
    def test_rain(self):
        self.assertFalse(decide(True,10,10,True)[0])
    def test_lock(self):
        z=Zone()
        for t in range(61):z.step(t,[20,20])
        self.assertTrue(z.lock)
        self.assertFalse(z.active)
        z.step(62,[60,60])
        self.assertFalse(z.lock)
    def test_routing(self):
        zs={}
        for n in range(1,4):
            topic=f'smart-irrigation/field{n}/telemetry'
            r=process(topic,b'{"zone-a":[22,28],"zone-b":[66,67]}',zs,1)
            self.assertEqual([x[1] for x in r],['OPEN','CLOSE'])
            self.assertEqual(r[0][0],topic.replace('telemetry','cmd/zone-a'))
        self.assertEqual(len(zs),6)
        self.assertEqual(process('other',b'{}',zs,2),[])
        self.assertEqual(process(topic,b'invalid',zs,3)[0][1],'CLOSE')
