"""Audit Hydros 21 SDI-12 transactions from a normalized capture."""
import argparse
import csv
import json
from pathlib import Path
import re
import sys


VALUE = re.compile(r"[+-](?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)")


def audit(rows, address):
    cycles = []
    pending = None
    previous_ms = -1
    for row in rows:
        ms = int(row["ms"])
        if ms < 0 or ms < previous_ms:
            raise ValueError("capture timestamps must be nonnegative and nondecreasing")
        previous_ms = ms
        command, response = row["tx"].strip(), row["rx"].strip()
        if command == address + "M!":
            if pending:
                cycles.append({"ms": pending["ms"], "status": "value_count_mismatch"})
                pending = None
            if not response:
                cycles.append({"ms": ms, "status": "no_response"})
            elif not re.fullmatch(re.escape(address) + r"[0-9]{3}[1-9]", response):
                cycles.append({"ms": ms, "status": "invalid_measurement_reply"})
            else:
                pending = {"ms": ms, "expected": int(response[-1]), "next_block": 0, "values": []}
        elif re.fullmatch(re.escape(address) + r"D[0-9]!", command) and pending:
            matches = VALUE.findall(response[1:])
            if not response:
                cycles.append({"ms": pending["ms"], "status": "missing_data_response"})
                pending = None
            elif not response.startswith(address) or "".join(matches) != response[1:]:
                cycles.append({"ms": pending["ms"], "status": "invalid_data_reply"})
                pending = None
            elif int(command[-2]) != pending["next_block"]:
                cycles.append({"ms": pending["ms"], "status": "unexpected_data_block"})
                pending = None
            else:
                pending["values"].extend(float(value) for value in matches)
                pending["next_block"] += 1
                received = len(pending["values"])
                if received == pending["expected"]:
                    cycles.append({"ms": pending["ms"], "status": "ok", "values": pending["values"]})
                    pending = None
                elif received > pending["expected"] or not matches or pending["next_block"] > 9:
                    cycles.append({"ms": pending["ms"], "status": "value_count_mismatch"})
                    pending = None
        else:
            raise ValueError(f"unexpected command or data block with no pending measurement at {ms} ms")
    if pending:
        cycles.append({"ms": pending["ms"], "status": "value_count_mismatch"})
    if not cycles:
        raise ValueError("capture has no measurement cycles")
    return {"address": address, "cycles": cycles,
            "failed_cycles": sum(row["status"] != "ok" for row in cycles)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--address", default="1")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9]", args.address):
        parser.error("address must be one ASCII alphanumeric character")
    try:
        with args.capture.open(encoding="utf-8-sig", newline="") as source:
            report = audit(csv.DictReader(source), args.address)
    except (OSError, ValueError, KeyError, AttributeError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(report["failed_cycles"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
