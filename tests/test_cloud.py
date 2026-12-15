import unittest
from cloud_model import recommend,Gateway
class Hybrid(unittest.TestCase):
    def test_connected(self):
        g=Gateway('1A')
        for i,v in enumerate((25,36,50)):
            d=recommend('1A',i,i,[v,v],g.controller.active)
            self.assertEqual(g.route(i,i,[v,v],d)[0],('OPEN','OPEN','CLOSE')[i])
    def test_outage(self):
        g=Gateway('1A')
        self.assertEqual(g.route(1,0,[25,25]),('OPEN','local fallback'))
        self.assertEqual(g.route(2,1,[25,25],rain=True)[0],'CLOSE')
        self.assertEqual(g.route(3,2,[25,25],recommend('1A',3,2,[25,25],False))[0],'OPEN')
    def test_reject(self):
        for patch in [dict(zone='2A'),dict(seq=42),dict(expires=0),dict(action='invalid')]:
            g=Gateway('1A')
            d=recommend('1A',0,0,[22,22],False)
            d.update(patch)
            self.assertEqual(g.route(0,0,[22,22],d),('CLOSE','rejected decision'))
    def test_wet_override(self):
        g=Gateway('1A')
        d=recommend('1A',1,0,[22,22],False)
        self.assertEqual(g.route(1,0,[50,52],d)[0],'CLOSE')
        self.assertEqual(g.route(1,0,[22,22],d)[0],'CLOSE')
