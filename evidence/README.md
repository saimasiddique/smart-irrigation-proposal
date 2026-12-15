# Interpreting the replay

The six means and valve indicators were transcribed from slide 1 of the team's FLUSion Wokwi MQTT proof of concept. Slide 2 documents message reception in the HiveMQ web client. The slides do not establish the precise controller thresholds, each probe value, prior valve states, network isolation or cloud execution.

Run `python edge/replay.py` from the project root. The reconstruction supplies the same mean at both depths because individual readings are unknown. A cold start reproduces five of six displayed states. At 31.5%, field 3A is inside the reconstructed 30–45% deadband. Starting it open gives the recorded outcome. That is one possible explanation, not evidence of which rule actually ran. Zero is valid in this virtual experiment and would require independent fault checks with physical sensors.

The interactive page has a separate Camp replay button. This uses synthetic probe pairs set to each reported mean. It holds the observations beside the predictions and marks edited inputs. Reset restores the interactive example. Neither mode connects to real actuators.
