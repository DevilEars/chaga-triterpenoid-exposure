"""Step-3 design check for the exposure-attainability rule.

The rule classifies a (compound, potency record, exposure record) triple as
attainable, not_attainable or indeterminate from the margin

    delta = log10(C_exposure_free) - log10(C_potency_free)

Neither free concentration is observed directly. What is published is a total
plasma concentration and a potency measured in protein-containing culture
medium, so the rule must convert both with an assumed unbound fraction. This
simulation asks whether it recovers the true classification when those
assumptions are wrong by a realistic factor, and whether the naive rule that
skips the conversion fails.

A rule that cannot pass this check is not locked.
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

    # Ground truth: free concentrations, independent of any assumption.
    c_pot_free = _loguniform(rng, 1e-9, 1e-5, n)
    c_exp_free = _loguniform(rng, 1e-10, 1e-6, n)
    true_delta = np.log10(c_exp_free) - np.log10(c_pot_free)

    # Nuisance factors, over the ranges seen in the step-2 literature.
    fu_plasma = _loguniform(rng, *dc["fu_plasma_range"], n)
    fu_medium = _loguniform(rng, *dc["fu_medium_range"], n)

    # What the literature reports.
    obs_potency_total = c_pot_free / fu_medium
    obs_exposure_total = c_exp_free / fu_plasma

    # What the analyst assumes, wrong by up to the committed fold error.
    ep = dc["fu_plasma_assumption_error_fold"]
    em = dc["fu_medium_assumption_error_fold"]
    fu_plasma_assumed = fu_plasma * np.exp(rng.uniform(-np.log(ep), np.log(ep), n))
    fu_medium_assumed = fu_medium * np.exp(rng.uniform(-np.log(em), np.log(em), n))

    naive_delta = np.log10(obs_exposure_total) - np.log10(obs_potency_total)
    locked_delta = np.log10(obs_exposure_total * fu_plasma_assumed) - np.log10(
        obs_potency_total * fu_medium_assumed
    )
    return true_delta, naive_delta, locked_delta


def _sign_error_rate(true_delta, est_delta, band):
    """Fraction misclassified among triples the rule is allowed to classify."""
    decided = np.abs(true_delta) >= band
    if not decided.any():
        return 0.0
    return float(np.mean(np.sign(est_delta[decided]) != np.sign(true_delta[decided])))


@pytest.fixture(scope="module")
def sim():
    cfg = load_config()
    return cfg, _simulate(cfg)


def test_locked_rule_recovers_truth_outside_indeterminate_band(sim):
    """The locked free-concentration rule must survive wrong fu assumptions."""
    cfg, (true_delta, _naive, locked) = sim
    band = cfg["estimand"]["indeterminate_band_log10"]
    rate = _sign_error_rate(true_delta, locked, band)
    assert rate <= cfg["design_check"]["max_locked_rule_error_rate"], (
        f"locked rule misclassifies {rate:.3f} of triples outside a {band} log10 "
        "band; widen the band or abandon the rule"
    )


def test_naive_total_concentration_rule_fails(sim):
    """Documents why the total-concentration comparison is not the primary rule."""
    cfg, (true_delta, naive, _locked) = sim
    band = cfg["estimand"]["indeterminate_band_log10"]
    rate = _sign_error_rate(true_delta, naive, band)
    assert rate >= cfg["design_check"]["max_naive_rule_error_rate"], (
        f"naive rule error rate {rate:.3f} is lower than expected; the stated "
        "reason for rejecting it no longer holds and the plan must be revised"
    )


def test_naive_rule_is_biased_toward_attainable(sim):
    """The omitted fu ratio shifts the naive margin upward, not symmetrically."""
    _cfg, (true_delta, naive, _locked) = sim
    assert np.mean(naive - true_delta) > 1.0


def test_indeterminate_band_is_justified_not_assumed(sim):
    """A band materially smaller than the committed one must not pass."""
    cfg, (true_delta, _naive, locked) = sim
    tight = _sign_error_rate(true_delta, locked, 0.1)
    assert tight > cfg["design_check"]["max_locked_rule_error_rate"], (
        "a 0.1 log10 band also passes, so the 1.0 log10 band is unjustified "
        "and should be narrowed"
    )
