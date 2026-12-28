"""Detect held-out data sources that are present in the development fetch.

A source declared held out is only held out if none of its records arrive
through another route. ChEMBL ingests PubChem BioAssay deposits, and the
NCI-60 DTP panel is among them, so a fetch of ChEMBL alone can contain DTP
data. This module makes that detectable from the repository rather than by
eye, so the declaration in `config.yaml` can be tested against the data.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any

# Markers that identify a held-out source inside another source's records.
# Only sources with a reliable textual marker appear here: PRISM and GDSC
# are not redistributed through ChEMBL in a form this can recognise, and a
# marker invented for them would give false confidence.
SOURCE_MARKERS: dict[str, tuple[str, ...]] = {
    "nci60_dtp": ("NCI human tumor cell line growth inhibition",),
}

MARKER_FIELDS: tuple[str, ...] = ("assay_description", "document_journal")


def record_sources(record: Mapping[str, Any]) -> set[str]:
    """Source keys whose marker appears in one record."""
    blob = " ".join(str(record.get(f) or "") for f in MARKER_FIELDS)
    return {
        source
        for source, markers in SOURCE_MARKERS.items()
        if any(m in blob for m in markers)
    }


def detect_sources(records: Iterable[Mapping[str, Any]]) -> dict[str, int]:
    """Count records carrying each recognisable source marker."""
    counts: dict[str, int] = {}
    for record in records:
        for source in record_sources(record):
            counts[source] = counts.get(source, 0) + 1
    return counts


def declared_held_out(config: Mapping[str, Any]) -> set[str]:
    """Sources the config declares held out."""
    return set(config.get("data", {}).get("held_out") or ())


def contamination(
    records: Iterable[Mapping[str, Any]], config: Mapping[str, Any]
) -> dict[str, int]:
    """Sources that are declared held out and are present in these records."""
    held_out = declared_held_out(config)
    return {s: n for s, n in detect_sources(records).items() if s in held_out}
