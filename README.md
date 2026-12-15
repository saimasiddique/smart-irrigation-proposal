# SoilSense — Smart Irrigation System

APIE Camp #11, Nepal · October 2026

**[Open the interactive SoilSense website](https://saimasiddique.github.io/smart-irrigation-proposal/)**

A proposed local-first IoT irrigation network for three agricultural fields. Soil moisture inputs at 20 cm and 40 cm inform irrigation decisions. The design uses ESP32 controllers, relay-controlled normally closed valves, Wi-Fi, IPv4 field VLANs, and a local MQTT edge server.

## Project materials

- [One-field Wokwi simulation](https://wokwi.com/projects/479985728567331841) — simulation link.
- [Wokwi reference files](wokwi/) — reconstructed source for the one-field simulation; not asserted to be the original camp firmware.
- [Cisco IOS network configuration](network-simulation/) — post-camp NetPilot-based reconstruction, with router and switch configuration, endpoint settings, addressing and cabling.
- [Network topology](network-simulation/topology/diagram.md).
- [Packet-tracing procedure](network-simulation/tests/packet-tracing.md) — manual verification steps; results pending.
- [Camp observation notes](evidence/README.md) — reported virtual sensor and valve observations.

## Network architecture

Three field VLANs (10, 20, 30), a management VLAN (99), and a separate routed edge LAN. The proposed MQTT broker resides on EDGE-01. An optional cloud bridge is a design concept, not a deployed AWS service.

## Reproduction and scope

Use the linked Wokwi project for the embedded simulation. For the network, follow the [Cisco reconstruction instructions](network-simulation/README.md), replacing lab credential placeholders before applying IOS commands. The Wokwi and network models are separate; end-to-end integration is not established.

The Cisco configuration files are provided for reproduction and inspection, not as evidence of a completed packet-tracing experiment. No Packet Tracer export, live cloud deployment, physical irrigation tests or measured water savings are claimed. The original camp work and later reference configurations are distinguished deliberately.

## Interactive web demonstration

[HTML simulator source](docs/index.html) — optional post-camp browser demonstration using synthetic inputs and illustrative thresholds. It is not evidence of a live deployment. GitHub Pages is enabled.

The browser demo includes synchronized irrigation controls, modeled MQTT/VLAN/ACL data flow and an interactive Three.js/WebGL 3D farm. These views share one synthetic state model; no live Wokwi integration or packet capture is claimed.

The four header tabs are Irrigation, Network (Packet Tracer-style logical workspace with PDU stepping), Data flow (MQTT payloads), and 3D farm. The PDU event list is modeled, not captured network traffic.

The 3D farm includes a guided repeating 36-second demonstration of moisture sampling, modeled MQTT, valve actuation, pump and drip irrigation, and moisture recovery. Manual control remains available. The guided cycle is illustrative and not a physical water-flow measurement.
