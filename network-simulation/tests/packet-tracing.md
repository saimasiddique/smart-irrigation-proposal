# Manual validation — not executed
In Packet Tracer, select Simulation mode, filter ARP and ICMP, and send Simple PDUs. Save screenshots/event details for each test. Repeat pings after ARP resolution.

| Source | Destination | Expected | Observed |
|---|---|---|---|
| Each field | Own gateway | Pass | Not run |
| Each field | 192.168.10.194 | Pass | Not run |
| Field 1 | 192.168.10.74 | Block | Not run |
| Field 2 | 192.168.10.138 | Block | Not run |
| Field 3 | 192.168.10.226 | Block | Not run |
| MGMT-PC | Each field | Pass | Not run |
| Each field | Edge with R1 Gi0/2 shut | Pass | Not run |

Inspect `show ip interface brief`, `show ip route`, `show access-lists`, `show vlan brief`, `show interfaces trunk`. Restore WAN using `no shutdown`. MQTT requires a real broker and client; a permitted TCP port is not evidence of MQTT operation.
