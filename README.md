# FLUSion | Three-field smart irrigation

**Start here.** Open [Irrigation-Demo.html](Irrigation-Demo.html) locally in a browser. Field 1 starts with a dry zone A (25%) and a wetter zone B (66.3%). Raise the first 20 cm reading to 70%. The mean reaches 49% and the simulated valve closes. Reset, then disconnect field 1 to see the timeout. No external service or real equipment is connected.

## Reproduce the evidence

- Choose **Camp replay** in the dashboard for a paused comparison of the six recorded zone means. [Observation notes](evidence/README.md) explain why field 3A differs on startup.
- Run `python edge/loopback.py` with Python 3.10+ for a local TCP test. This opens a temporary loopback-only port and four MQTT clients. It uses a minimal test broker and the actual Python message processor. It does not require Docker, Internet access, Paho or Mosquitto. See [message log](evidence/loopback.txt).
- [Test results](evidence/tests.txt) include a separate cloud-policy model in edge/cloud_model.py. It models expiry, zone binding, rain, source sequence and fallback. It does not authenticate a sender and is not attached to the live broker or deployed on AWS.
- On Windows, run `python verify.py` from this folder for the cross-platform Python test suite, replay and loopback test. The two other test programs below require Node and a C++ compiler.

## Provenance and scope

APIE Camp #11, Nepal · Team FLUSion · 2026. The original team proposed an irrigation network. The camp demonstration used virtual moisture inputs, relay indicators and MQTT telemetry. This repository is a new, AI-assisted follow-up reconstructed from project notes. The network lab, offline demo and new code were developed after camp. No original source files or team slides are included. The simulated results do not measure water savings.

| Component | Purpose | Verification |
|---|---|---|
| Irrigation-Demo.html | Standalone interactive replica, six zones | JavaScript logic checked with a DOM stub. Browser rendering pending |
| wokwi/ | Reconstructed one-field ESP32 sketch, diagram and libraries | C++ policy checked. Wokwi run pending |
| edge/ and compose.yaml | Three software field clients simulated by one process, local broker and controller | Python policy and message routing checked. Loopback MQTT passed. Mosquitto and Docker pending |
| [cml/](cml/README.md) | Router, VLAN switch, management interface, three field stand-ins and an edge host | YAML and link checks passed. Import and packet tests pending |

### Three ways to experiment

1. **Offline.** Move the sliders, simulate rain, disconnect a field or wait 60 seconds. The demo runs locally with synthetic values and does not listen to MQTT.
2. **Wokwi.** Start an ESP32 DevKit C V4 project. Copy all four files from wokwi/ into matching files in the editor. Add PubSubClient through Library Manager if necessary. Leave NETWORK at 0. Start simulation and open the serial monitor at 115200. Pots 1/2 represent zone A at 20/40 cm, pots 3/4 zone B. GPIO 34/35/32/33 supply the readings. GPIO 26/27 control the relay indicators. Expect the green LED on for dry A, blue off for wet B. Verify the simulated NO contact follows OPEN before interpreting the LEDs. Reset after the timeout or wet the soil to release the lock. Wokwi ADC readings may differ from ideal percentages.
3. **Local MQTT.** From this folder with Docker Compose installed run the commands below. The field publisher cycles through dry, intermediate and wet inputs. Compare command topics across fields. The default broker is anonymous and restricted to the host loopback port for an isolated test. Never expose it to the Internet.

```sh
docker compose up --build
# After testing press Ctrl+C, then
docker compose down
```

For a manual test start only the controller and broker with `docker compose up --build broker edge`. In two other terminals from this folder run the subscriber first, then the publisher.

```sh
docker compose exec broker mosquitto_sub -v -t 'smart-irrigation/field1/cmd/+'
docker compose exec broker mosquitto_pub -t smart-irrigation/field1/telemetry -m '{"zone-a":[22,28],"zone-b":[65.6,67],"rain":false}'
```

Expect zone-a OPEN and zone-b CLOSE. Without another reading, the controller sends CLOSE for A after about 12 seconds. Commands are non-retained QoS 0. The simulated field publisher logs commands. The optional ESP32 client also publishes actual simulated output to smart-irrigation/field1/state/zone-a and zone-b.

### Integration boundaries

For connected firmware set NETWORK to 1 **only** in a lab with a reachable private broker and private gateway. Set FIELD to 1, 2 or 3 with a unique ID per instance. The public Wokwi gateway cannot be assumed to reach the private edge address. Stop the synthetic publisher before connecting another publisher for the same field. The firmware checks local moisture before accepting OPEN, closes on loss of permission and uses its own runtime limit. The browser replica, CML network and Wokwi are separate experiments until connected and verified.

The proposed AWS IoT Core bridge, weather service, Lambda rules and SMS gateway remain design extensions. The rain flag is a test input. This version operates entirely locally. The illustrative thresholds are 30% start, 45% stop, 60 s continuous limit and 12 s stale timeout. These settings have no agronomic calibration. No pump, mains power or actual irrigation equipment should be connected. A production system would need independent protection, authenticated transport, sensor validation, persistence and field testing.

### Reproduce checks from this directory

```sh
PYTHONPATH=edge python3 -m unittest discover -s tests -v
g++ -std=c++11 tests/valve.cpp -o /tmp/valve-test && /tmp/valve-test
node tests/demo_logic.js
python3 cml/build.py
```

The generator needs PyYAML. Optional browser test: install Python Playwright and its Chromium build, then run `python tests/demo.py`. Save field and network evidence separately with test date, input, expected outcome and observed output. Avoid posting restricted camp material, credentials, or teammate details.
