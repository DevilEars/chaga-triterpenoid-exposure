"""Step-3 design check for the exposure-attainability rule.

The rule classifies a (compound, potency record, exposure record) triple from

    delta = log10(C_exposure_free) - log10(C_potency_free)

Neither free concentration is observed: published potency is a nominal
concentration in protein-containing medium, published exposure is a total
plasma concentration, so the rule converts both with an assumed unbound
fraction. This simulation asks which rules survive the nuisance factors found
in the step-2 review, and records the two that do not.

Three results are asserted, so that each stays true of the committed config:

1. The free-concentration rule works on uncensored records.
2. It FAILS once solubility-censored records are included, which is why the
   plan excludes them rather than treating censoring as a minor covariate.
3. The broad estimand (free concentration at the site of action under a
   realistic oral exposure) cannot be recovered at any band, which is why the
   bridging assumption is limited to converted published numbers.

A rule that cannot pass its own check is not locked. Reporting the two
failures is required by step 3 of the protocol, not optional.
"""

import numpy as np
import pytest

from research.config import load_config


def _loguniform(rng, lo, hi, n):
    return np.exp(rng.uniform(np.log(lo), np.log(hi), n))


def _simulate(cfg):
    dc = cfg["design_check"]
    rng = np.random.default_rng(dc["seed"])
    n = dc["n_scenarios"]

    # Ground truth, independent of any assumption.
    c_pot_free = _loguniform(rng, *dc["potency_free_range_M"], n)
    c_plasma_free = _loguniform(rng, *dc["exposure_free_range_M"], n)

    # Nuisance factors over the step-2 ranges.
    fu_plasma = _loguniform(rng, *dc["fu_plasma_range"], n)
    fu_medium = _loguniform(rng, *dc["fu_medium_range"], n)
    solubility = _loguniform(rng, *dc["solubility_range_M"], n)
    kp_uu = _loguniform(rng, *dc["kp_uu_range"], n)
    relevance = _loguniform(rng, *dc["exposure_relevance_range"], n)

    # Observables. A potency needing more compound than dissolves is reported
    # at the ceiling, which is what makes it censored.
    nominal_needed = c_pot_free / fu_medium
    obs_potency = np.minimum(nominal_needed, solubility)
    censored = nominal_needed > solubility
    obs_exposure = c_plasma_free / fu_plasma

    # Assumed unbound fractions, wrong by up to the committed fold error.
    ep = dc["fu_plasma_assumption_error_fold"]
    em = dc["fu_medium_assumption_error_fold"]
    fu_p_hat = fu_plasma * np.exp(rng.uniform(-np.log(ep), np.log(ep), n))
    fu_m_hat = fu_medium * np.exp(rng.uniform(-np.log(em), np.log(em), n))

    naive = np.log10(obs_exposure) - np.log10(obs_potency)
    locked = np.log10(obs_exposure * fu_p_hat) - np.log10(obs_potency * fu_m_hat)
    truth_narrow = np.log10(c_plasma_free) - np.log10(c_pot_free)
    truth_broad = np.log10(c_plasma_free * kp_uu * relevance) - np.log10(c_pot_free)
    return {
        "censored": censored,
        "naive": naive,
        "locked": locked,
        "truth_narrow": truth_narrow,
        "truth_broad": truth_broad,
    }


def _error_rate(truth, estimate, band, mask=None):
    """Sign-error rate among triples the rule is allowed to classify."""
    sel = np.abs(truth) >= band
    if mask is not None:
        sel = sel & mask
    if not sel.any():
        return float("nan")
    return float(np.mean(np.sign(estimate[sel]) != np.sign(truth[sel])))


@pytest.fixture(scope="module")
def sim():
    cfg = load_config()
    return cfg, _simulate(cfg)


def test_locked_rule_works_on_uncensored_records(sim):
    cfg, s = sim
    band = cfg["estimand"]["indeterminate_band_log10"]
    rate = _error_rate(s["truth_narrow"], s["locked"], band, ~s["censored"])
    assert rate <= cfg["design_check"]["max_locked_rule_error_rate"], (
        f"locked rule misclassifies {rate:.3f} of uncensored triples outside a "
        f"{band} log10 band; widen the band or abandon the rule"
    )


def test_locked_rule_fails_when_censored_records_are_included(sim):
    """Recorded failure: this is why censored records are excluded, not modelled."""
    cfg, s = sim
    band = cfg["estimand"]["indeterminate_band_log10"]
    rate = _error_rate(s["truth_narrow"], s["locked"], band)
    assert rate > cfg["design_check"]["max_locked_rule_error_rate"], (
        f"including censored records now gives {rate:.3f} error, within the "
        "threshold; the stated reason for excluding them no longer holds"
    )


def test_broad_estimand_is_unrecoverable(sim):
    """Recorded failure: free plasma is not free concentration at the site."""
    cfg, s = sim
    band = cfg["estimand"]["indeterminate_band_log10"]
    rate = _error_rate(s["truth_broad"], s["locked"], band)
    assert rate >= cfg["design_check"]["min_broad_estimand_error_rate"], (
        f"broad estimand error {rate:.3f} is lower than recorded; the limited "
        "bridging assumption may need revisiting"
    )


def test_naive_total_concentration_rule_fails(sim):
    cfg, s = sim
    band = cfg["estimand"]["indeterminate_band_log10"]
    rate = _error_rate(s["truth_narrow"], s["naive"], band, ~s["censored"])
    assert rate >= cfg["design_check"]["min_naive_rule_error_rate"]


def test_indeterminate_band_is_justified_not_assumed(sim):
    """A band much smaller than the committed one must not also pass."""
    cfg, s = sim
    tight = _error_rate(s["truth_narrow"], s["locked"], 0.1, ~s["censored"])
    assert tight > cfg["design_check"]["max_locked_rule_error_rate"]
