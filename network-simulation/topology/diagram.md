```mermaid
flowchart TD
 R1 ---|802.1Q| SW1
 R1 --- EDGE[EDGE-01]
 R1 --- ISP1 --- AWS[AWS-IoT-SIM]
 SW1 ---|VLAN 99| MGMT[MGMT-PC]
 SW1 ---|VLAN 10| AP1[AP-01] -. Wi-Fi .- F1[ESP32-01 substitute]
 SW1 ---|VLAN 20| AP2[AP-02] -. Wi-Fi .- F2[ESP32-02 substitute]
 SW1 ---|VLAN 30| AP3[AP-03] -. Wi-Fi .- F3[ESP32-03 substitute]
```
