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
| Betulinic acid potency records in ChEMBL | 645 convertible, median 12,700 nM |
| Above the measured water solubility, 43.8 nM | 99.5 % |
| Above the measured plant-extract solubility, 1,970.7 nM | 94.0 % |
| Flagged censored by ChEMBL's relation operator | 9.1 % |

The literature flags about a tenth of its own censoring. The paper's primary
finding is therefore that finding, and the attainability comparison becomes a
short secondary section rather than the point.

A later provenance check, run before the lock, found that NCI-60 DTP data is
already inside the ChEMBL development set: one complete 60-cell-line GI50
panel arrives as a PubChem BioAssay deposit (`src_id` 7, document
`CHEMBL1201862`) and was fetched and examined with everything else; the same
deposit contributes 52 of betulin's 227 records, and none of inotodiol's four.
NCI-60 was
therefore moved from held out to development, and the two predictions that
named it were rewritten. The earlier claim in this plan and in `config.yaml`
that no NCI-60 value had been seen was false; it is corrected rather than
quietly dropped. `tests/test_provenance.py` now fails if a source declared
held out is detectable in the development fetch, so this cannot recur
silently.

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
medium protein, essentially never reported, and demonstrably decisive: Seibert
and colleagues found EC50 values linearly correlated with medium albumin
concentration, with EC50 ratios with and without 4 % albumin ranging from about
1 to 500 across compounds (10.1016/s0887-2333(02)00014-0), and a companion
study found that raising bovine serum albumin from 1.2 to 40 mg/mL raised EC50
values 3.4- to 34.4-fold, with availability further reduced for the most
hydrophobic compounds by partitioning into lipids
(10.1016/s0300-483x(02)00085-9). Both are cited as support for the premise and
for the committed `fu_medium` range, not for a value specific to these
triterpenoids; neither paper was read in full. Further nuisance factors: aqueous solubility and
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
`scripts/01_fetch.py`, **including the NCI-60 DTP GI50 panel that ChEMBL
carries as a PubChem BioAssay deposit**. Held out until lock: **PRISM, GDSC**.

NCI-60 was initially declared held out. It is not: 60 records, covering 60
distinct cell lines, all GI50, all from document `CHEMBL1201862`, were in the
development fetch from the start. All 60 carry no relation operator — and they
are the only convertible records in the whole set that carry none — and all 60
exceed the plant-extract ceiling. Removing them moves the headline share above
that ceiling from 0.9395 to 0.9333 and leaves all 39 surviving records intact,
so the primary result does not depend on them; the predictions did, and were
rewritten.

The exposure side is **not** held out. Every pharmacokinetic number in this
study was examined during the step 2 review. Predictions in section 6 are
therefore predictions about held-out *potency* data combined with already-seen
exposure data, and are weaker than clean out-of-sample predictions. Saying
otherwise would be false, and an earlier draft of this plan did say otherwise.

Solubility anchors come from the abstract of Jäger 2007
(10.1055/s-2007-967106): 0.02 µg/mL in water, 0.9 µg/mL in a pH 7.3 aqueous
plant extract, 40.1 µg/mL at pH 11.5, with the excess over the water limit
attributed to biocolloid interactions. The full text could not be reached, so
the measurement method and its detection limit are unverified. Because that
anchor rests on one unreachable abstract, the committed multiverse adds two
deliberately over-generous ceilings, 10 µM and 100 µM, so the result is
reported across three orders of magnitude.

Surviving records in the development set, counting only betulinic acid records
that ChEMBL marks with `standard_relation` `=` and whose `standard_value`
falls at or below each ceiling. Of 664 fetched records, 645 convert to a
positive nanomolar value and 526 of those carry relation `=`. Shares below are
of the 645 convertible records.

| Solubility ceiling | nM | Records surviving | Share of 645 |
|---|---|---|---|
| Water (Jäger, 0.02 µg/mL) | 43.8 | 3 | 0.5 % |
| Interpolated | 438.0 | 8 | 1.2 % |
| Plant extract, pH 7.3 (0.9 µg/mL) | 1,970.7 | 39 | 6.0 % |
| Over-generous | 10,000 | 171 | 26.5 % |
| Very over-generous | 100,000 | 513 | 79.5 % |

These counts come from ChEMBL's curated `standard_*` fields, which
`src/research/potency.py` uses. The raw `value`/`units` fields give 445
convertible records and 31 at the plant-extract ceiling, because 141 records
carry no raw unit; the `standard_*` figures are the ones reported.

At the two measured ceilings the attainability comparison therefore rests on 3
and 39 records. That is not a distribution, and those records are not a random
subset: they are the measurements from studies that happened to test at low
concentrations. The attainability comparison is accordingly reported as
illustrative and explicitly underpowered, and the methods finding — that almost
no usable potency measurement for this compound sits below a defensible
solubility ceiling — is the primary result.

## 4. Design check, with its failures

`tests/test_design_check.py` simulates 200,000 triples with known true free
concentrations, draws the nuisance factors over the step-2 ranges including a
solubility ceiling, a tissue-to-plasma free ratio and an exposure-relevance
factor, perturbs the assumed unbound fractions by up to 3-fold (plasma) and
5-fold (medium), and asks which rules recover the true classification.

The simulated solubility range is `[1e-8, 1e-4]` M, widened from `[1e-8, 1e-6]`
so that it covers every committed multiverse ceiling. "Classifiable" is the
share of triples whose true delta lies outside the band, after masking — the
denominator of the error rate, not the rule's own yield.

| Rule and estimand | Error outside the 1.0 band | Classifiable |
|---|---|---|
| Free-concentration rule, uncensored records | 0.0004 | 22.4 % |
| Free-concentration rule, all records | **0.170** | 62.5 % |
| Total-concentration rule, uncensored records | **0.450** | 22.4 % |
| Free-concentration rule against the site-of-action estimand | **0.382** | 85.3 % |

Under the narrower `[1e-8, 1e-6]` range these were 0.0004 (9.0 % classifiable),
0.307, 0.302 and 0.534. The locked rule's error is unchanged at 0.0004 under
both; widening moves the recorded failures but does not repair any of them.

Two failures are recorded rather than designed around, as step 3 requires.
Including solubility-censored records takes the rule to 17 % error, which is
why censored records are excluded and not modelled as a covariate. The
site-of-action estimand reaches 38 % error, because Kp,uu and the
realistic-exposure factor together span six orders of magnitude that the rule
does not see; that estimand is abandoned, not hedged. 58 % of simulated triples
are censored under the widened range, against 94 % of real records above the
plant-extract ceiling, so the simulation understates censoring, and by more
than it did under the narrower range.

The price of the surviving rule is the evaluable share: 22 % of simulated
triples under the widened range, 9 % under the narrower one. That figure is a
property of the simulated ranges, so the number that constrains the paper is
the real surviving-record count in section 3 — 3 records at the water ceiling
and 39 at the plant-extract ceiling. The real count belongs in the abstract
rather than a limitations paragraph.

## 5. Multiverse

Nine dimensions committed in `config.yaml` before the multiverse runs: potency
summary; plasma f_u; medium f_u; analyte inflation; exposure reference;
potency endpoint; exposure metric; censoring treatment; solubility ceiling.
The primary result is stable only if the classification is identical at every
point.

## 6. Predictions, committed before held-out potency data

- **P1.** In held-out **PRISM and GDSC** data, the share of betulinic acid
  potency values above 1,970.7 nM exceeds 0.80, as it does in ChEMBL (0.94).
  NCI-60 is no longer named here: its values are development data, and in the
  panel already seen the share is 60/60, so a prediction about it would be a
  restatement.
- **P2.** Explicit censoring understates solubility limitation: in **PRISM and
  GDSC**, the share flagged censored by the source's own operator is below the
  share above the ceiling. In ChEMBL this holds (9.0 % against 94.0 %), but
  that comparison is weakened by provenance: **every** convertible ChEMBL
  record with no relation operator is from the NCI-60 deposit — all 60 of
  them — so the unflagged group is entirely one ingestion artefact and not
  literature practice. Excluding the deposit leaves 585 records split 526 `=`,
  58 `>`, 1 `>=` and none unflagged, giving 10.1 % flagged against 93.3 %
  above the ceiling, so the gap holds without depending on the deposit at
  all.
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
