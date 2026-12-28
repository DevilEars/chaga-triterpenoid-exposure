"""Known-answer tests for the potency normalisation code."""

import math

import pytest

from research.chembl import retry_after_seconds
from research.potency import above_ceiling, censoring, normalise, to_nanomolar

MW_BA = 456.70


class _Resp:
    def __init__(self, headers):
        self.headers = headers


def test_nanomolar_passthrough():
    assert to_nanomolar(12700.0, "nM", MW_BA) == 12700.0


def test_micromolar_and_molar_conversion():
    assert to_nanomolar(1.0, "uM", MW_BA) == pytest.approx(1000.0)
    assert to_nanomolar(1.0, "M", MW_BA) == pytest.approx(1e9)


def test_mass_concentration_conversion_known_answer():
    """0.02 ug/mL of betulinic acid is 43.8 nM at MW 456.70."""
    assert to_nanomolar(0.02, "ug.mL-1", MW_BA) == pytest.approx(43.79, abs=0.01)
    assert to_nanomolar(0.9, "ug.mL-1", MW_BA) == pytest.approx(1970.7, abs=0.1)


def test_unknown_units_give_none():
    assert to_nanomolar(1.0, "ppm", MW_BA) is None
    assert to_nanomolar(1.0, None, MW_BA) is None
    assert to_nanomolar(None, "nM", MW_BA) is None


def test_censoring_labels():
    assert censoring("=") == "exact"
    assert censoring(">") == "censored"
    assert censoring(">=") == "censored"
    assert censoring(None) == "unknown"


def test_normalise_simulated_records():
    recs = [
        {"standard_value": "100", "standard_units": "nM", "standard_relation": "="},
        {
            "standard_value": "0.02",
            "standard_units": "ug.mL-1",
            "standard_relation": ">",
        },
        {"standard_value": None, "standard_units": None, "standard_relation": None},
    ]
    out = normalise(recs, "betulinic_acid")
    assert [r["censoring"] for r in out] == ["exact", "censored", "unknown"]
    assert out[0]["nM"] == 100.0
    assert out[1]["nM"] == pytest.approx(43.79, abs=0.01)
    assert out[2]["nM"] is None


def test_above_ceiling_known_answer():
    vals = [10.0, 100.0, 1000.0, 10000.0]
    assert above_ceiling(vals, 44.0) == 0.75
    assert above_ceiling(vals, 50000.0) == 0.0
    assert above_ceiling([], 44.0) == 0.0
    assert above_ceiling([None, 0.0, 100.0], 44.0) == 1.0


def test_retry_after_numeric_header_wins_over_backoff():
    assert (
        retry_after_seconds(_Resp({"Retry-After": "7"}), attempt=0, pause=10.0) == 7.0
    )


def test_retry_after_is_capped():
    assert (
        retry_after_seconds(_Resp({"Retry-After": "99999"}), 0, 10.0, cap=300.0)
        == 300.0
    )


def test_retry_after_absent_falls_back_to_backoff():
    assert retry_after_seconds(_Resp({}), attempt=2, pause=10.0) == 30.0
    assert retry_after_seconds(None, attempt=0, pause=5.0) == 5.0


def test_retry_after_http_date_is_accepted():
    secs = retry_after_seconds(
        _Resp({"Retry-After": "Wed, 21 Oct 2099 07:28:00 GMT"}), 0, 10.0, cap=300.0
    )
    assert math.isclose(secs, 300.0)
