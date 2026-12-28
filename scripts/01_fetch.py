#!/usr/bin/env python3
"""01_fetch.py — fetch the potency records the analysis runs on.

Downloads are recorded in data/raw/MANIFEST.json with URL, date and SHA-256.
Raw data is never committed. Re-running overwrites the raw files and appends a
fresh manifest entry, so a later run can be compared with an earlier one.
"""

from pathlib import Path

from research.chembl import fetch_activities
from research.config import load_config
from research.potency import POTENCY_TYPES


def main() -> None:
    cfg = load_config()
    compounds = cfg.get("compounds", {})
    raw = Path("data/raw")
    for name, meta in compounds.items():
        chembl_id = meta.get("chembl_id")
        if not chembl_id:
            print(f"Skipped {name} (no chembl_id in config.yaml)")
            continue
        dest = raw / f"chembl_{name}_activities.json"
        records = fetch_activities(chembl_id, POTENCY_TYPES, dest)
        if records is None:
            print(f"Skipped {name} (ChEMBL unreachable)")
        else:
            print(f"Fetched {name}: {len(records)} potency records -> {dest}")


if __name__ == "__main__":
    main()
