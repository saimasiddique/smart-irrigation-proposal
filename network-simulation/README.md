# SoilSense — APIE network simulation
Cisco IOS configuration source for manual reconstruction of saved NetPilot design SoilSense_APIE_Network_v1. This is a revised, unexecuted configuration package, not a .pkt export or a validated experiment.

See [topology](topology/diagram.md), [cabling](topology/links.csv), [addresses](topology/ip-addressing.csv), [configs](configs/) and [validation procedure](tests/packet-tracing.md).

Use Cisco 2911 routers and 2960-24TT switch. Connect devices as specified. Replace CHANGE_ME values with distinct lab-only passwords before applying configurations. Enter enable and configure terminal before pasting IOS files. Generate SSH RSA keys on R1 and SW1 using `crypto key generate rsa` (choose 2048 bits if supported), then verify SSH. Configure APs and wireless laptops in their GUI using the text specifications. Save with `copy running-config startup-config`. The edge and cloud are placeholders; cloud uses documentation-only IP addresses. Local MQTT port 1883 is unencrypted and intended only for isolated lab testing.

Revisions from saved design: corrected non-contiguous ACL wildcard, added switch SVI and management restriction, narrowed edge/cloud rules and replaced credentials. No runtime validation performed. Packet captures and .pkt file are not included. Wokwi firmware simulation: https://wokwi.com/projects/479985728567331841 .
