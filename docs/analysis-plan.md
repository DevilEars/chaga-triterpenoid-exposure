# Analysis plan (step 3, pre-lock draft)

Not locked. This draft is circulated for independent methods review before the
config is committed with a lock date, as the pre-locking protocol in AGENTS.md
requires.

## 1. Quantity and nuisance factors

**Quantity.** For each (compound, potency record, exposure record) triple,

    delta = log10(C_exposure_free) - log10(C_potency_free)

both as free (unbound) molar concentrations. Classification: `attainable` if
delta >= 1.0, `not_attainable` if delta <= -1.0, `indeterminate` otherwise. The
1.0 log10 band is not a convention; it is the value the step-3 design check
shows is needed (section 3).

Neither free concentration is observed. Published potency is measured in
protein-containing culture medium; published exposure is a total plasma
concentration. The rule therefore converts both using an assumed unbound
fraction, and its validity depends on those assumptions.

**Nuisance factors, from the step-2 review:**

1. Plasma unbound fraction. Betulinic acid is 99.97-99.99% bound in mouse, rat
   and dog plasma, so f_u is 1e-4 to 3e-4. Human plasma untested. Inotodiol's
   binding is unmeasured.
2. Assay medium protein content, which sets the unbound fraction in vitro.
   Essentially never reported; serum supplementation is typically 5-10%.
3. Analyte definition. One inotodiol study used alkaline hydrolysis, so its
   measurement is total including conjugates.
4. Reference route for bioavailability, intravenous versus intraperitoneal. The
   two inotodiol studies use one each and their F values are not commensurable.
5. Formulation: aqueous, surfactant suspension, microemulsion, nanoparticle.
   No study characterises a plain aqueous preparation.
6. Species and strain: CD-1, BALB/c, ICR mice; Sprague-Dawley, Wistar rats.
7. Potency endpoint and exposure duration: GI50 at 48 h is not LC50 at 72 h.
8. Disease state, which shifted triterpenoid kinetics in immunosuppressed and
   liver-injured rats.
9. Chaga origin, host tree, wild versus cultured material, preparation method.

**Handled with public data:** 1 for betulinic acid, 3, 4, 5, 6, 7, 8, 9.
**Not handled:** 2 (assay medium protein is not reported, so it enters only as a
committed range), 1 for inotodiol and betulin (unmeasured, so those compounds
can reach `indeterminate` but not `not_attainable`). Compound stability and
solubility limits in medium are also unreported and are **not** handled; they
are a stated limitation, not a modelled factor.

## 2. Development data

Development set: **ChEMBL**. Held out until lock: **NCI-60 DTP, PRISM, GDSC**.

The split is deliberate rather than convenient. During the data-access check of
2026-12-27, five ChEMBL activity records for betulinic acid were surfaced
incidentally while testing whether the API returned usable records: four
GI50/IC50 values and one assay description. No NCI-60, PRISM or GDSC value has
been seen. Quarantining ChEMBL as the development set confines the known
contamination to the set where design work is permitted and leaves the held-out
sources clean.

## 3. Design check

`tests/test_design_check.py` simulates 20,000 triples with known true free
concentrations, generates the observable total-plasma and in-medium values
through randomly drawn nuisance factors over the step-2 ranges, then perturbs
the analyst's assumed unbound fractions by up to 3-fold (plasma) and 5-fold
(medium) and asks whether each rule recovers the true classification.

Results, reproducible by running the test:

| Rule | Error rate outside the 1.0 log10 band |
|---|---|
| Locked free-concentration rule | 0.0005 |
| Naive total-concentration rule | 0.4498 |

The naive rule is also biased by +2.41 log10 (95% range 1.70 to 3.12) toward
`attainable`, because it omits the f_u ratio entirely. It is therefore rejected
as the primary rule and retained only as a reported sensitivity bound. At a 0.1
log10 band the locked rule errs 6.0% of the time, which is why the band is 1.0
and not smaller. 63% of simulated triples fall outside the band and can be
classified; the remaining 37% are indeterminate by construction.

The check can fail: if the locked rule exceeded 1% error the test fails and the
rule is not locked, and if the naive rule fell below 20% error the stated reason
for rejecting it would no longer hold and the plan would need revision. Both
conditions are asserted.

## 4. Multiverse

Ranges committed in `config.yaml` before the multiverse runs: potency summary
(median, 10th percentile, minimum across lines); f_u plasma for betulinic acid
(1e-4, 2e-4, 3e-4); f_u medium (0.01, 0.05, 0.10, 0.20); analyte inflation for
hydrolysed measurements (1, 2, 5); exposure reference (oral only, oral and IP,
any route); potency endpoint (GI50, IC50, LC50, never pooled). The primary
result is stable only if the classification is identical at every point.

## 5. Predictions, committed before held-out data

- **P1.** For betulinic acid, delta is negative at every multiverse point, i.e.
  `not_attainable`.
- **P2.** The total-concentration comparison classifies at least one
  specification as `attainable`, demonstrating that the total-versus-free
  decision alone can flip the conclusion.
- **P3.** For inotodiol, at least one specification is `indeterminate` rather
  than `not_attainable`, because its plasma binding is unmeasured.

Wrong predictions are reported as wrong.

## 6. What this design can and cannot conclude

It **can** say whether published free-concentration exposures reach published
free-concentration cytotoxic potencies, for these compounds, in animals, under
stated assumptions, and whether that answer is stable across the multiverse.

It **cannot** say that chaga does or does not have anticancer activity. A
negative result bounds one mechanism, direct triterpenoid cytotoxicity at
attainable free concentrations, and says nothing about polysaccharides, immune
effects, receptor-level pharmacology at sub-cytotoxic concentrations (inotodiol
is an LXR-beta agonist with EC50 below 10 nM, far below any cytotoxic
concentration), or local gut-lumen concentrations, which are not plasma
concentrations and may be orders of magnitude higher. It also cannot establish
human exposure, which is unmeasured for all three compounds.

If potency and attainable exposure are separated by several orders of
magnitude, the conclusion is that systemic triterpenoid cytotoxicity is not a
plausible mechanism at measured exposures, not that chaga is inert. If they
overlap, the conclusion is only that the comparison is indeterminate and that
better exposure data would be required, because an overlap sitting inside the
1.0 log10 band is exactly the region the design check says the rule cannot
resolve.

Numbers in this plan come from the committed test. Numbers in the manuscript
will come from `results/numbers.json` through the render script.
