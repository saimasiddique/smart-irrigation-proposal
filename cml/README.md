# Field isolation and edge connectivity

Import **irrigation.yaml** as a lab in CML 2.x. The target definitions are IOSv, IOSvL2 and four Alpine Linux hosts. Use a CML instance licensed for at least six concurrent nodes. This lab is isolated. It contains no IOS images, Internet uplink, cloud account or real crop equipment.

```mermaid
flowchart TB
 R[R1 · Gi0/2] --- E[EDGE-01 · .194]
 R ---|Gi0/1 to Gi0/0 · 802.1Q| S[SW1 · .226]
 S ---|Gi0/1 · VLAN 10| A[Field 1 · .10]
 S ---|Gi0/2 · VLAN 20| B[Field 2 · .74]
 S ---|Gi0/3 · VLAN 30| C[Field 3 · .138]
```

All addresses use the prefix 192.168.10. The field hosts stand in for ESP32s behind bridged APs. Wireless propagation and radio association are outside this experiment.

|Segment|Network|Gateway|Host|Reserved AP|
|---|---|---|---|---|
|10|.0/26|.1|.10|.2|
|20|.64/26|.65|.74|.66|
|30|.128/26|.129|.138|.130|
|Direct edge|.192/27|.193|.194|—|
|99 management|.224/28|.225|.226|—|

## Run and record

1. Import, check the interface labels and start all nodes. If your CML release rejects the legacy YAML format, create the six nodes manually as shown above, then paste R1.cfg and SW1.cfg in their startup configuration editors. Set each Alpine startup script to the matching .sh file. Verify the router sees Gi0/1 and Gi0/2 before starting.
2. On SW1 check `show vlan brief` and `show interfaces trunk`. On R1 check `show ip interface brief` and `show ip route connected`. Expect three field subinterfaces plus management and a direct edge route.
3. Each field should reach its own gateway and `ping -c 3 192.168.10.194`. FIELD1 should **not** reach .74, .138 or .226. Test the other directions too. Compare `show access-lists` counters on R1 before and after testing. If a host has an extra DHCP address, remove that DHCP configuration before interpreting results.
4. No broker is preinstalled on EDGE-01. For a TCP-only check use a disposable listener on EDGE-01 (`nc -l -p 1883` on BusyBox builds supporting this syntax) and `echo field1 | nc -w 3 192.168.10.194 1883` on FIELD1. Repeat with a fresh listener per field. This checks TCP transport only. Stop the listener before starting a broker.
5. For an integrated test use a prepared Linux VM on the edge link with the same IP and Docker Compose installed. Use the root compose stack with the fields service omitted, binding port 1883 to 192.168.10.194 only on this isolated segment. Preload images and clients offline. From a field with mosquitto clients, subscribe to `smart-irrigation/field1/cmd/+` and publish the sample in the root README to the matching telemetry topic. Expect OPEN for A and CLOSE for B. The ACL limits IP destinations but does not authorize topics.
6. Record image versions, console output, date and actual pass/fail in results.csv. No CML runtime results are claimed. To regenerate the files use Python 3 with PyYAML and run `python build.py` in this directory.

Reference for lab file layout: https://github.com/CiscoDevNet/cml-community/blob/master/lab-topologies/basic-forwarding-behavior.yaml
