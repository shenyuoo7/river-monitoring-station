# Mayfly Hydros 21 interface bring-up evidence

This host tool audits a normalized CSV of timestamp, sent command and received text for the Mayfly's Hydros 21 SDI-12 probe. It checks addressed measurement replies and ordered D0 through D9 value blocks. The report preserves the values as sent and separates missing replies, mismatches and recovered samples. In the bundled synthetic capture, one absent response is followed by a complete reply.

The [monitoring kit sketch](https://github.com/EnviroDIY/ModularSensors/blob/master/examples/EnviroDIY_Monitoring_Kit/EnviroDIY_Monitoring_Kit.ino) uses D7 and default address 1. The [Mayfly v1.1 revB Eagle schematic](https://github.com/EnviroDIY/EnviroDIY_Mayfly_Logger/blob/88b434182fcbb3217dd84b5f9127a65274a43600/hardware/Mayfly_v1p1/Mayfly_v1p1_revB.sch) connects J11 and J12 pin 2 to D7 and pin 4 to GND. Pin 3 instead routes through JP4 for J11 and JP3 for J12. Review jumper position and the matching adapter from the [upstream build guide](https://www.envirodiy.org/knowledge-base/building-an-envirodiy-monitoring-station/) before evaluating a connector. The normalizer strips line endings and service-request records. It does not interpret analog waveform voltage, logic timing, probe accuracy or board protection.

## Replay

```text
python -B sdi12_capture.py demo.csv
```

## Regression checks

```text
python -B -m unittest discover -s . -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
