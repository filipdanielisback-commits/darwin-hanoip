#!/usr/bin/env python3
"""Validate the hanoip compatibility data and its documentation table."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "devices" / "hanoip" / "compatibility.json"
DEFAULT_DOC = ROOT / "docs" / "HARDWARE-COMPATIBILITY.md"
STATUSES = {
    "CONFIRMED",
    "W.I.P.",
    "NOT INVESTIGATED",
    "NOT IMPLEMENTED",
    "BLOCKED",
    "TESTING",
    "SUPPORTED",
}
EXPECTED_COMPONENTS = [
    "Moto G60 device audit",
    "ARM64 architecture",
    "Wi-Fi",
    "Bluetooth",
    "Display",
    "Touchscreen",
    "GPU",
    "Audio",
    "Storage",
    "USB",
    "Battery and charging",
    "Sensors",
    "Camera",
    "Cellular modem",
]
START = "<!-- compatibility-table:start -->"
END = "<!-- compatibility-table:end -->"


def validate_data(data: Any) -> list[str]:
    """Return validation errors; no hardware or network access is performed."""
    errors: list[str] = []
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        return ["schema_version must be 1"]
    components = data.get("components")
    if not isinstance(components, list):
        return ["components must be a list"]

    names: list[str] = []
    for index, row in enumerate(components):
        prefix = f"components[{index}]"
        if not isinstance(row, dict):
            errors.append(f"{prefix} must be an object")
            continue
        name, status = row.get("component"), row.get("status")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{prefix}.component must be a non-empty string")
        else:
            names.append(name)
        if status not in STATUSES:
            errors.append(f"{prefix}.status is not an allowed status: {status!r}")
        evidence = row.get("evidence")
        if not isinstance(evidence, list) or any(not isinstance(item, str) or not item.strip() for item in evidence):
            errors.append(f"{prefix}.evidence must be a list of non-empty strings")
        elif status != "NOT INVESTIGATED" and not evidence:
            errors.append(f"{prefix} needs evidence for status {status}")

        if status == "SUPPORTED":
            verification = row.get("verification")
            required = ("target_os", "test_name", "observed_on", "result")
            if not isinstance(verification, dict) or any(
                not isinstance(verification.get(key), str) or not verification[key].strip()
                for key in required
            ):
                errors.append(
                    f"{prefix}.verification must name target_os, test_name, observed_on, and result"
                )
            elif verification.get("result", "").upper() != "PASS":
                errors.append(f"{prefix}.verification.result must be PASS for SUPPORTED")

    if names != EXPECTED_COMPONENTS:
        errors.append("component names and order must match the hanoip tracker")
    return errors


def render_table(data: dict[str, Any]) -> str:
    rows = ["| Component | Status |", "|---|---|"]
    rows.extend(f"| {row['component']} | {row['status']} |" for row in data["components"])
    return "\n".join(rows)


def validate_document(data: dict[str, Any], document: str) -> list[str]:
    if START not in document or END not in document:
        return ["compatibility table markers are missing"]
    table = document.split(START, 1)[1].split(END, 1)[0].strip()
    if table != render_table(data):
        return ["documentation table does not match compatibility.json"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="compatibility JSON path")
    parser.add_argument("--document", type=Path, default=DEFAULT_DOC, help="Markdown tracker path")
    args = parser.parse_args()
    try:
        data = json.loads(args.data.read_text(encoding="utf-8"))
        document = args.document.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError) as error:
        parser.error(str(error))
    errors = validate_data(data)
    if not errors:
        errors.extend(validate_document(data, document))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Compatibility metadata valid: {len(data['components'])} components")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
