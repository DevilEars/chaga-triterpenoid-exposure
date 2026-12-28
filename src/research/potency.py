"""Normalise ChEMBL potency records to molar units and flag censoring.

Reported potencies arrive in mixed units and with a relation operator that may
be absent. Both matter: a value in ug/mL is not comparable with one in nM
without the molecular weight, and a value whose relation is '>' is a bound
rather than a measurement. Solubility-limited values usually carry no operator
at all, so an explicit-censoring count is a lower bound on censoring.
"""

from __future__ import annotations

from typing import Any

# g/mol
MOLECULAR_WEIGHT = {
    "betulinic_acid": 456.70,
    "betulin": 442.72,
    "inotodiol": 442.72,
}

POTENCY_TYPES = ("GI50", "IC50", "LC50", "TGI", "EC50")


def to_nanomolar(value: float, units: str | None, mw: float) -> float | None:
    """Convert a reported potency to nM, or None when the units do not allow it."""
    if value is None or units is None:
        return None
    if units == "nM":
        return float(value)
    if units == "uM":
        return float(value) * 1e3
    if units == "M":
        return float(value) * 1e9
    if units == "ug.mL-1":
        return float(value) / mw * 1e6
    if units == "ng.mL-1":
        return float(value) / mw * 1e3
    return None


def censoring(relation: str | None) -> str:
    """Classify a record's relation operator."""
    if relation is None:
        return "unknown"
    if relation == "=":
        return "exact"
    return "censored"


def normalise(records: list[dict[str, Any]], compound: str) -> list[dict[str, Any]]:
    """Add nM values and censoring labels to raw ChEMBL activity records."""
    mw = MOLECULAR_WEIGHT[compound]
    out = []
    for rec in records:
        value = rec.get("standard_value")
        value = float(value) if value is not None else None
        out.append(
            {
                "compound": compound,
                "standard_type": rec.get("standard_type"),
                "standard_units": rec.get("standard_units"),
                "standard_relation": rec.get("standard_relation"),
                "censoring": censoring(rec.get("standard_relation")),
                "nM": to_nanomolar(value, rec.get("standard_units"), mw),
                "assay_chembl_id": rec.get("assay_chembl_id"),
                "document_chembl_id": rec.get("document_chembl_id"),
                "data_validity_comment": rec.get("data_validity_comment"),
            }
        )
    return out


def above_ceiling(values_nM: list[float], ceiling_nM: float) -> float:
    """Share of values above a solubility ceiling. Empty input gives 0.0."""
    vals = [v for v in values_nM if v is not None and v > 0]
    if not vals:
        return 0.0
    return sum(v > ceiling_nM for v in vals) / len(vals)
