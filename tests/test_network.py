import unittest, re, ipaddress as ip
from pathlib import Path
import json
base=Path(__file__).resolve().parents[1]
class Wiring(unittest.TestCase):
    def test_diagram(self):
        d=json.loads((base/'wokwi/diagram.json').read_text())
        ids={p['id'] for p in d['parts']}|{'$serialMonitor'}
        ends=[]
        for src,dst,*_ in d['connections']:
            for pin in [src,dst]:
                self.assertIn(pin.split(':')[0],ids)
                ends.append(pin)
        for gpio in (34,35,32,33,26,27):
            self.assertEqual(ends.count(f'esp:{gpio}'),1)

class Plan(unittest.TestCase):
    def setUp(self):
        self.root=base/'cml'
        self.r=(self.root/'R1.cfg').read_text()
        self.s=(self.root/'SW1.cfg').read_text()
    def test_no_overlap(self):
        nets=[ip.ip_interface(addr+'/'+mask).network for addr,mask in re.findall(r'ip address ([0-9.]+) ([0-9.]+)',self.r)]
        self.assertEqual(len(nets),5)
        for i,net in enumerate(nets):
            self.assertTrue(net.subnet_of(ip.ip_network('192.168.10.0/24')))
            for other in nets[:i]:self.assertFalse(other.overlaps(net))
    def test_hosts(self):
        for name in ('FIELD1','FIELD2','FIELD3','EDGE-01'):
            src=(self.root/(name+'.sh')).read_text()
            host=ip.ip_interface(re.search(r'addr replace (\S+)',src)[1])
            gateway=ip.ip_address(src.split('via ')[1].strip())
            self.assertIn(gateway,host.network)
            self.assertIn(f'ip address {gateway} {host.network.netmask}',self.r)
    def test_acl_and_vlan(self):
        self.assertIn('allowed vlan 10,20,30,99',self.s)
        for i in range(1,4):
            addr='192.168.10.'+str(64*(i-1)+10)
            self.assertIn(f'FIELD{i} in',self.r)
            sub=self.r.split('interface GigabitEthernet0/1.'+str(10*i)+'\n')[1].split('!')[0]
            self.assertIn(f'encapsulation dot1Q {10*i}',sub)
            self.assertIn(f'ip access-group FIELD{i} in',sub)
            rules=self.r.split(f'extended FIELD{i}\n')[1].split('!')[0].strip().splitlines()
            self.assertEqual([r.strip() for r in rules],[
                f'permit tcp host {addr} host 192.168.10.194 eq 1883',
                f'permit icmp host {addr} host 192.168.10.194 echo',
                f'permit icmp host {addr} host 192.168.10.{64*(i-1)+1} echo',
                'deny ip any any'])
            access=self.s.split('interface GigabitEthernet0/'+str(i)+'\n')[1].split('!')[0]
            self.assertIn(f'access vlan {10*i}',access)
