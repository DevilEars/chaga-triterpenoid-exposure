# Analysis plan (step 3, revision 2, pre-lock)

Not locked. This revision follows an independent methods referee pass that
returned "do not lock as written", and a measurement of the ChEMBL development
set that changed the paper's shape. The first draft is at commit `815dd4a`;
what follows replaces it.

## 0. What changed, and why

The referee's central criticism was that the first design check could not fail
for anything outside its own generative model, and that solubility and
precipitation could invalidate the potency numbers themselves. Both were
correct. Measuring the development set then showed the problem is not marginal:

| Finding | Value |
|---|---|
| Betulinic acid potency records in ChEMBL | 646 convertible, median 12,700 nM |
| Above the measured water solubility, 43.8 nM | 99.5 % |
| Above the measured plant-extract solubility, 1,970.7 nM | 94.0 % |
| Flagged censored by ChEMBL's relation operator | 9.0 % |

The literature flags about a tenth of its own censoring. The paper's primary
finding is therefore that finding, and the attainability comparison becomes a
short secondary section rather than the point.

## 1. Quantity, bridging assumption and nuisance factors

**Quantity.** For each (compound, potency record, exposure record) triple,

    delta = log10(C_exposure_free) - log10(C_potency_free)

as free molar concentrations. `attainable` if delta >= 1.0, `not_attainable`
if delta <= -1.0, `indeterminate` otherwise. The band is the width the design
check requires, not a convention.

**Bridging assumption, explicit and limited.** Free plasma concentration, after
f_u conversion, is treated as a *numerical surrogate* for the free
concentration that produced the reported in-vitro potency, under the free-drug
hypothesis. It is not a claim that free plasma equals free concentration at a
tumour, nor that the free-drug hypothesis holds for these lipophilic, poorly
soluble compounds. Section 4 shows the site-of-action version of the question
cannot be recovered from these data at any band, which is why the assumption is
stated as a limit rather than a step.

**Nuisance factors.** Plasma unbound fraction (betulinic acid 1e-4 to 3e-4 in
mouse, rat and dog; human untested; inotodiol and betulin unmeasured); assay
medium protein, essentially never reported; aqueous solubility and
precipitation; non-specific binding to plasticware and cells; analyte
definition, free parent against hydrolysed conjugates; reference route for
bioavailability, intravenous against intraperitoneal; formulation; species and
strain; potency endpoint and exposure duration; exposure metric and duration
matching; tissue-to-plasma free ratio; disease state; chaga origin and
preparation; compound instability over the assay.

Handled from public data: plasma f_u for betulinic acid, analyte definition,
route, formulation, species, endpoint, disease state, chaga origin. Entering
only as committed ranges: medium f_u, solubility. Not handled and stated as
limitations: non-specific binding, cell density and passage, Kp,uu, instability,
and plasma f_u for inotodiol and betulin.

## 2. Scope

| Compound | Potency records | Oral PK | In the comparison |
|---|---|---|---|
| Betulinic acid | 646 | Yes | Yes |
| Betulin | 220 | No | Content analysis only |
| Inotodiol | 4 | Yes | No, too few records |

The comparison exists for betulinic acid alone. Inotodiol keeps a place in the
discussion because its LXR-beta agonism at sub-10 nM is a different and
attainable kind of activity, which the cytotoxicity question does not touch.

## 3. Development data, stated accurately

Development: **ChEMBL**, fetched and characterised in full by
`scripts/01_fetch.py`. Held out until lock: **NCI-60 DTP, PRISM, GDSC**.

The exposure side is **not** held out. Every pharmacokinetic number in this
study was examined during the step 2 review. Predictions in section 6 are
therefore predictions about held-out *potency* data combined with already-seen
exposure data, and are weaker than clean out-of-sample predictions. Saying
otherwise would be false, and an earlier draft of this plan did say otherwise.

Solubility anchors come from the abstract of Jäger 2007
(10.1055/s-2007-967106): 0.02 µg/mL in water, 0.9 µg/mL in a pH 7.3 aqueous
plant extract, 40.1 µg/mL at pH 11.5, with the excess over the water limit
attributed to biocolloid interactions. The full text could not be reached, so
the measurement method and its detection limit are unverified.

## 4. Design check, with its failures

`tests/test_design_check.py` simulates 200,000 triples with known true free
concentrations, draws the nuisance factors over the step-2 ranges including a
solubility ceiling, a tissue-to-plasma free ratio and an exposure-relevance
factor, perturbs the assumed unbound fractions by up to 3-fold (plasma) and
5-fold (medium), and asks which rules recover the true classification.

| Rule and estimand | Error outside the 1.0 band | Classifiable |
|---|---|---|
| Free-concentration rule, uncensored records | 0.0004 | 9.0 % |
| Free-concentration rule, all records | **0.307** | 62.5 % |
| Total-concentration rule, uncensored records | **0.302** | 9.0 % |
| Free-concentration rule against the site-of-action estimand | **0.534** | 85.3 % |

Two failures are recorded rather than designed around, as step 3 requires.
Including solubility-censored records takes the rule to 31 % error, which is
why censored records are excluded and not modelled as a covariate. The
site-of-action estimand reaches 53 % error, worse than chance, because Kp,uu
and the realistic-exposure factor together span six orders of magnitude that
the rule does not see; that estimand is abandoned, not hedged. 82 % of
simulated triples are censored under these ranges, against 94 % of real records
above the plant-extract ceiling, so the simulation is if anything optimistic.

The price of the surviving rule is that it classifies 9 % of triples. That is
the paper's honest reach, and it belongs in the abstract rather than a
limitations paragraph.

## 5. Multiverse

Nine dimensions committed in `config.yaml` before the multiverse runs: potency
summary; plasma f_u; medium f_u; analyte inflation; exposure reference;
potency endpoint; exposure metric; censoring treatment; solubility ceiling.
The primary result is stable only if the classification is identical at every
point.

## 6. Predictions, committed before held-out potency data

- **P1.** In held-out NCI-60 data, the share of betulinic acid potency values
  above 1,970.7 nM exceeds 0.80, as it does in ChEMBL (0.94).
- **P2.** Explicit censoring understates solubility limitation: the share
  flagged censored is below the share above the ceiling.
- **P3.** After excluding censored records, delta is negative at every
  multiverse point.

Wrong predictions are reported as wrong.

## 7. What this can and cannot conclude

It **can** say what share of published betulinic acid cytotoxicity values lie
above the compound's measured solubility, how much of that the source databases
flag, and whether, among records that survive that filter, converted free
exposures reach converted free potencies under stated assumptions.

It **cannot** say that chaga does or does not have anticancer activity; that
human free concentrations ever reach or fail to reach a cytotoxic level, human
pharmacokinetics being absent for all three compounds; anything about
polysaccharides, immune effects, LXR agonism at sub-cytotoxic concentrations,
or gut-lumen concentrations; or that free plasma represents free concentration
at a site of action.

A large separation supports only the statement that direct cytotoxicity by free
parent triterpenoids is not a plausible mechanism at the plasma exposures
measured in the included studies. An overlap inside the band supports only
"indeterminate".

Numbers in this plan come from the committed test and from
`scripts/01_fetch.py`. Numbers in the manuscript will come from
`results/numbers.json` through the render script.
