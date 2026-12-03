"""Evaluate an offline patch pilot from inventory and results CSV snapshots."""

import argparse
import csv
from pathlib import Path
import sys


def read_devices(path, columns, choices):
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, strict=True)
        if rows.fieldnames != columns:
            raise ValueError(f"{path.name}: expected columns {', '.join(columns)}")
        for row in rows:
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError(f"{path.name}, line {rows.line_num}: missing or extra field")
            record = {key: value.strip() for key, value in row.items()}
            for field, valid in choices.items():
                if record[field] not in valid:
                    raise ValueError(f"{path.name}, line {rows.line_num}: invalid {field}")
            device_id = record["device_id"]
            if device_id in records:
                raise ValueError(f"{path.name}: duplicate device {device_id}")
            records[device_id] = record
    return records


def evaluate(inventory, results):
    pilot = {device_id: device for device_id, device in inventory.items() if device["ring"] == "pilot"}
    if not pilot:
        raise ValueError("Inventory contains no pilot devices.")
    unknown = results.keys() - inventory.keys()
    if unknown:
        raise ValueError(f"Results contain unknown devices: {', '.join(sorted(unknown))}")

    blockers = []
    for device_id, device in sorted(pilot.items()):
        result = results.get(device_id)
        if result is None:
            blockers.append(f"{device_id}: missing results")
            continue

        issues = []
        expected = device["target_build"]
        if result["observed_build"] != expected:
            issues.append(f"expected build {expected}, observed {result['observed_build']}")
        if result["restart_pending"] == "true":
            issues.append("restart pending")
        if result["smoke_test"] != "pass":
            issues.append(f"smoke test {result['smoke_test']}")
        if issues:
            blockers.append(f"{device_id}: {'; '.join(issues)}")

    return len(pilot), blockers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()

    try:
        inventory = read_devices(
            args.inventory,
            ["device_id", "ring", "target_build"],
            {"ring": {"pilot", "production"}},
        )
        results = read_devices(
            args.results,
            ["device_id", "observed_build", "restart_pending", "smoke_test"],
            {"restart_pending": {"true", "false"}, "smoke_test": {"pass", "fail", "pending"}},
        )
        count, blockers = evaluate(inventory, results)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"INPUT ERROR: {exc}", file=sys.stderr)
        return 2

    if blockers:
        print(f"HOLD: {len(blockers)} of {count} pilot devices blocked.")
        for blocker in blockers:
            print(f"- {blocker}")
        return 1

    print(f"GO: all {count} pilot devices meet the lab criteria.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
