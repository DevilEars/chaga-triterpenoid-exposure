"""Known-answer tests for held-out source detection, plus a check on real data."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from research.config import load_config
from research.provenance import (
    contamination,
    declared_held_out,
    detect_sources,
    record_sources,
)

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

DTP = {
    "assay_description": (
        "PUBCHEM_BIOASSAY: NCI human tumor cell line growth inhibition assay. "
        "Data for the SN12C Renal cell line. (Class of assay: confirmatory)"
    ),
    "document_journal": None,
}
LITERATURE = {
    "assay_description": "Cytotoxicity against human MCF7 cells",
    "document_journal": "J Nat Prod",
}


def test_marker_identifies_a_dtp_record():
    assert record_sources(DTP) == {"nci60_dtp"}


def test_marker_does_not_fire_on_literature_records():
    assert record_sources(LITERATURE) == set()


def test_detect_sources_counts_only_matching_records():
    assert detect_sources([DTP, LITERATURE, DTP]) == {"nci60_dtp": 2}


def test_contamination_is_empty_when_the_source_is_not_declared_held_out():
    cfg = {"data": {"held_out": ["prism", "gdsc"]}}
    assert contamination([DTP, LITERATURE], cfg) == {}


def test_contamination_reports_a_declared_source_that_is_present():
    cfg = {"data": {"held_out": ["nci60_dtp", "prism"]}}
    assert contamination([DTP, LITERATURE], cfg) == {"nci60_dtp": 1}


def test_nci60_is_not_declared_held_out():
    """It is inside the ChEMBL development fetch; calling it held out is false."""
    assert "nci60_dtp" not in declared_held_out(load_config())


@pytest.mark.parametrize("name", ["betulinic_acid", "betulin", "inotodiol"])
def test_development_fetch_contains_no_declared_held_out_source(name):
    path = RAW / f"chembl_{name}_activities.json"
    if not path.exists():
        pytest.skip(f"{path.name} not fetched; run scripts/01_fetch.py")
    found = contamination(json.loads(path.read_text()), load_config())
    assert not found, (
        f"{path.name} contains records from sources declared held out: {found}; "
        "either the declaration is wrong or the fetch is contaminated"
    )
