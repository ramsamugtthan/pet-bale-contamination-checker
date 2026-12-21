#!/usr/bin/env python3
"""Check PET bale inspection metrics against Grade A/B/C tolerance limits."""

from __future__ import annotations

import argparse
import json
from typing import Sequence

GRADES = {
    "A": {"min_pet": 94.0, "max_pvc": 0.05, "max_moisture": 1.5, "max_other": 4.0},
    "B": {"min_pet": 88.0, "max_pvc": 0.2, "max_moisture": 3.0, "max_other": 8.0},
    "C": {"min_pet": 80.0, "max_pvc": 0.5, "max_moisture": 5.0, "max_other": 14.0},
}


def evaluate_bale(pet_pct: float, pvc_pct: float, moisture_pct: float, other_pct: float) -> dict[str, object]:
    for grade in ("A", "B", "C"):
        lim = GRADES[grade]
        if (
            pet_pct >= lim["min_pet"]
            and pvc_pct <= lim["max_pvc"]
            and moisture_pct <= lim["max_moisture"]
            and other_pct <= lim["max_other"]
        ):
            return {"grade": grade, "accepted": True, "issues": []}
    issues: list[str] = []
    lim = GRADES["C"]
    if pet_pct < lim["min_pet"]:
        issues.append(f"PET {pet_pct}% below minimum {lim['min_pet']}%")
    if pvc_pct > lim["max_pvc"]:
        issues.append(f"PVC {pvc_pct}% exceeds max {lim['max_pvc']}%")
    if moisture_pct > lim["max_moisture"]:
        issues.append(f"Moisture {moisture_pct}% exceeds max {lim['max_moisture']}%")
    if other_pct > lim["max_other"]:
        issues.append(f"Other contaminants {other_pct}% exceed max {lim['max_other']}%")
    return {"grade": "REJECT", "accepted": False, "issues": issues}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Grade a PET bale sample for contamination.")
    parser.add_argument("--pet", type=float, required=True, help="PET percentage.")
    parser.add_argument("--pvc", type=float, default=0.0, help="PVC contamination percentage.")
    parser.add_argument("--moisture", type=float, default=0.0, help="Moisture percentage.")
    parser.add_argument("--other", type=float, default=0.0, help="Other non-PET percentage.")
    args = parser.parse_args(argv)

    res = evaluate_bale(args.pet, args.pvc, args.moisture, args.other)
    print(json.dumps(res, indent=2))
    return 0 if res["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
