from pathlib import Path
import yaml
out=Path(__file__).resolve().parent
nodes=[]
links=[]
def node(name,kind,x,y,conf,count):
    ios=kind.startswith('ios')
    ports=[dict(id='i0',label='Loopback0',type='loopback')] if ios else []
    for i in range(count):
        ports.append(dict(id='i'+str(i+int(ios)),label=f'GigabitEthernet0/{i}' if ios else 'eth0',slot=i,type='physical'))
    nodes.append(dict(id='n'+str(len(nodes)),label=name,node_definition=kind,x=x,y=y,interfaces=ports,configuration=conf, tags=[]))
    (out/(name+('.cfg' if ios else '.sh'))).write_text(conf+'\n')
def link(a,p,b,q):
    links.append(dict(id='l'+str(len(links)),n1='n'+str(a),i1='i'+str(p),n2='n'+str(b),i2='i'+str(q)))
def host(name,x,y,ip,mask,gw):
    node(name,'alpine',x,y,f'''#!/bin/sh
hostname {name}
ip link set eth0 up
ip addr replace 192.168.10.{ip}/{mask} dev eth0
ip route replace default via 192.168.10.{gw}''',1)
r='''hostname R1
no ip domain lookup
ip routing
interface GigabitEthernet0/1
 no ip address
 no shutdown
!
interface GigabitEthernet0/2
 ip address 192.168.10.193 255.255.255.224
 no shutdown
!'''
s='''hostname SW1
no ip domain lookup
vlan 10
 name FIELD1
vlan 20
 name FIELD2
vlan 30
 name FIELD3
vlan 99
 name MANAGEMENT
interface Vlan99
 ip address 192.168.10.226 255.255.255.240
 no shutdown
ip default-gateway 192.168.10.225
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,99
 no shutdown
!'''
for n in (1,2,3):
    offset=64*(n-1)
    r+=f'''
ip access-list extended FIELD{n}
 permit tcp host 192.168.10.{offset+10} host 192.168.10.194 eq 1883
 permit icmp host 192.168.10.{offset+10} host 192.168.10.194 echo
 permit icmp host 192.168.10.{offset+10} host 192.168.10.{offset+1} echo
 deny ip any any
!
interface GigabitEthernet0/1.{10*n}
 encapsulation dot1Q {10*n}
 ip address 192.168.10.{offset+1} 255.255.255.192
 ip access-group FIELD{n} in
!'''
    s+=f'''
interface GigabitEthernet0/{n}
 switchport mode access
 switchport access vlan {10*n}
 spanning-tree portfast
 no shutdown
!'''
r+='''
interface GigabitEthernet0/1.99
 encapsulation dot1Q 99
 ip address 192.168.10.225 255.255.255.240
!
end'''
node('R1','iosv',0,-160,r,4)
node('SW1','iosvl2',0,0,s+'\nend',4)
host('EDGE-01',260,-160,194,27,193)
link(0,2,1,1)
link(0,3,2,0)
for n in (1,2,3):
    host(f'FIELD{n}',(n-2)*230,170,10+(n-1)*64,26,1+(n-1)*64)
    link(1,n+1,n+2,0)
lab=dict(lab=dict(title='FLUSion - three field irrigation',description='Isolated IPv4 edge network. Alpine endpoints represent field controllers.',notes='See README.md for acceptance tests.',version='0.2.2'),nodes=nodes,links=links,annotations=[])
class Block(yaml.SafeDumper):pass
Block.add_representer(str,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else None))
path=out/'irrigation.yaml'
path.write_text(yaml.dump(lab,Dumper=Block,sort_keys=False))
data=yaml.safe_load(path.read_text())
ports={(n['id'],p['id']) for n in data['nodes'] for p in n['interfaces'] if p['type']=='physical'}
used=[(l['n'+i],l['i'+i]) for l in data['links'] for i in '12']
assert len(set(used))==len(used)==10 and set(used)<=ports
assert len(data['nodes'])==6
print('Valid YAML, 6 nodes, 5 links, 10 unique physical endpoints')
