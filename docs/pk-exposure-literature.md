# Chaga triterpenoid exposure: pharmacokinetics and preparation content

Step 2 of the chaga-triterpenoid-exposure paper. Written before any potency data has been
examined and before any analysis rule has been drafted, so that it can be cited in the
pre-locking record as what was known at design time.

## Summary

The contingency written into step 2 does not trigger: **inotodiol has published exposure
data**, two independent mouse studies with full pharmacokinetic parameters, so the paper
does not narrow to betulinic acid. The narrowing that *is* warranted is different and was
not anticipated — **betulin has no usable oral exposure data at all**, only an endotracheal
nanoformulation study, so betulin should be retained for the preparation-content side of
the paper and dropped from the exposure comparison.

No human pharmacokinetic data exists for any of the three compounds. The exposure side of
this paper is animal-only, and that is a property of the literature, not a gap I can close
by searching harder.

Two numbers changed when I read the inotodiol papers in full rather than from their
abstracts, and both would have propagated into the analysis as errors. They are flagged in
place below.

## Betulinic acid

### Plasma protein binding is the governing quantity

The most consequential number in this entire literature is not a concentration, it is a
binding fraction. In mouse, rat and dog plasma, betulinic acid at 15 and 25 µg/mL was
99.99% bound to serum proteins, and at 5 µg/mL it was at least 99.97% bound
([Cheng 2003](https://doi.org/10.1002/rcm.1155)) (not read in full). That places the free
fraction between roughly 1 × 10⁻⁴ and 3 × 10⁻⁴. Human plasma was not among the species
tested. Any comparison of in-vitro potency to plasma concentration must therefore state
explicitly whether it is comparing against total or free drug, because the two differ by
three to four orders of magnitude, and the answer to the paper's question may differ
depending on which is chosen. This is a free parameter and belongs in the multiverse, not
in a footnote.

### Animal exposure, at doses far above anything dietary

The reference animal study dosed CD-1 mice intraperitoneally at 250 or 500 mg/kg and
modelled the data as two-compartment first-order
([Udeani 1999](https://doi.org/10.1002/1099-081x%28199911%2920:8%3C379::aid-bdd198%3E3.0.co;2-c))
(not read in full). Serum concentrations peaked at 0.15 and 0.23 h, elimination half-lives
were 11.5 and 11.8 h, and total clearance was 13.6 and 13.5 L/kg/h. The paper reports a
Cmax of 300.9 µg/mL with an AUC of 3504 µg·h/mL and Tmax of 3.90 h — but those are the
parameters **in skin**, not serum, and the abstract does not give a serum Cmax. Do not
carry the 300.9 µg/mL figure forward as a plasma concentration; I could not open the full
text to recover the serum value. Tissue distribution at 24 h ran, in descending order,
perirenal fat, ovary, spleen, mammary gland, uterus, bladder, lymph node, liver, small
intestine, caecum, lung, thymus, colon, kidney, skin, heart, brain — a lipophilic
distribution with brain last. The study was run as part of the NCI Rapid Access to
Intervention in Development programme, which is the high-water mark of betulinic acid's
formal development.

### Oral exposure is reported almost entirely as fold-improvements

The formulation literature consistently reports ratios rather than absolute exposures,
which makes it nearly useless for an attainability calculation. Spray-dried mucoadhesive
microparticles in Sprague-Dawley rats raised Cmax 3.90-fold and AUC 7.41-fold over
unformulated betulinic acid ([Godugu 2014](https://doi.org/10.1371/journal.pone.0089919))
(not read in full), and PLGA nanoparticles at a single 100 mg oral dose in Wistar rats
raised t½, Cmax and Tmax over parent compound
([Kumar 2018](https://doi.org/10.2147/IJN.S157391)) (not read in full). Neither abstract
gives the absolute values, and the baseline being improved on is what this paper needs.

The one directly usable oral figure comes from a plant extract rather than pure compound:
after oral administration of *Orthosiphon stamineus* leaf extract to rats, peak plasma
betulinic acid was 1.2 ± 0.3 µg/mL at 1 h
([Akowuah 2008](https://doi.org/10.31083/ph.2008.8596)) (not read in full). This is the closest
published analogue to drinking a plant decoction, and it is the single most relevant
exposure datapoint in the review.

Betulinic acid also appears in multi-analyte triterpenic-acid panels dosed as *Ziziphus
jujuba* extract in rats, where its kinetics shifted in immunosuppressed and liver-injured
animals ([Li 2018a](https://doi.org/10.1016/j.jchromb.2018.01.026);
[Li 2018b](https://doi.org/10.3390/ijms19072047)) (both not read in full). Those are useful
as evidence that disease state changes triterpenoid kinetics — a nuisance factor — but the
doses are extract-defined rather than compound-defined.

### No human data

I found no human pharmacokinetic study of betulinic acid. It has been described as under
development for metastatic melanoma ([Cheng 2003](https://doi.org/10.1002/rcm.1155)) (not
read in full) and entered the NCI RAID programme
([Udeani 1999](https://doi.org/10.1002/1099-081x%28199911%2920:8%3C379::aid-bdd198%3E3.0.co;2-c))
(not read in full), but neither leads to a published human exposure dataset. Treat human
exposure as unmeasured.

## Betulin

Betulin has no oral pharmacokinetic study I could find. The available work entrapped
betulin in a nanosystem and gave it endotracheally to rats, finding highest concentrations
in lung and liver, lowest in heart, no blood–brain barrier penetration, 1.3-fold higher
lung availability than free betulin, and detection in blood at 15 min versus 1 h for free
betulin ([Pozharitskaya 2017](https://doi.org/10.1007/s13318-016-0340-7)) (not read in
full). Endotracheal delivery of a nanoformulation tells us nothing about what a decoction
achieves. **Recommendation: drop betulin from the exposure comparison and keep it only in
the preparation-content analysis.** Confidence: high — this is an absence of data, not a
judgement call.

## Inotodiol

Two mouse studies, both read in full, and they do not agree in the way their abstracts
suggest.

**Kim 2021** dosed eight-week-old female BALB/c mice with inotodiol suspended in 0.5%
polysorbate 80 ([Kim 2021](https://doi.org/10.3390/plants10081631)). Intravenous bolus at
2 mg/kg gave Cmax 2582 ng/mL, AUC₀₋t 109,500 ng·min/mL, T½ 49.35 min and Vd 0.281 mL. Oral
bolus **at 20 mg/kg** gave Tmax 40 min, Cmax 49.56 ng/mL, AUC₀₋t 6176 ng·min/mL and T½
138.6 min. Absolute oral bioavailability was 0.45%, which the authors place alongside
β-sitosterol at 0.42% and campesterol at 0.63% — consistent with a poorly absorbed
non-polar sterol. Two details are in the full text only: the species is mouse, not rat,
and the oral dose is 20 mg/kg, which the abstract omits entirely while giving the 2 mg/kg
intravenous dose. An analysis built from that abstract would have computed bioavailability
against the wrong denominator.

**Nguyen 2023** dosed eight-week-old male ICR mice with an inotodiol microemulsion in 1–2%
Tween-80 ([Nguyen 2023](https://doi.org/10.3390/antiox12020447)). Oral 4.5 mg/kg gave
AUC₀₋₂₄ₕ 341.81 ng·h/mL and Cmax 88.05 ng/mL, with bioavailability falling from 41.32% at
4.5 mg/kg to 33.28% at 8.0 mg/kg.

**The apparent 90-fold discrepancy between 0.45% and 41.32% is partly an artefact and must
not be reported as a formulation effect.** Nguyen's bioavailability is computed against
*intraperitoneal* administration, by F = (AUC₀₋₂₄,po / Dose_po) / (AUC₀₋₂₄,ip / Dose_ip) ×
100, which is a relative bioavailability; intraperitoneal absorption of a poorly soluble
sterol is itself incomplete, so the denominator is not a true 100% reference. Kim's 0.45%
is absolute, against intravenous. The two figures are not commensurable. Compounding this,
Kim's "plain" suspension already contained 0.5% polysorbate 80, so neither study
characterises inotodiol in an aqueous vehicle, and neither is a model of chaga tea.

A third study reports that inotodiol, developed under the code CE9A215, crosses the
blood–brain barrier and accumulates in brain, and is an LXRβ-selective agonist with EC50
below 10 nM and no LXRα activation up to 1000 nM
([Ban 2025](https://doi.org/10.1016/j.biopha.2025.117895)) (not read in full). That matters
twice over: it is a third exposure datapoint, and an EC50 under 10 nM for a receptor
target is far below the cytotoxic concentrations this paper is about, which means
inotodiol may well have on-target pharmacology at attainable exposures even if it has no
attainable cytotoxic activity. Those are different claims and the paper should keep them
apart.

One methodological catch for the analysis: Kim's sample preparation included alkaline
hydrolysis, so the measured analyte is total inotodiol including conjugates, which inflates
apparent exposure relative to free parent compound.

## Triterpenoid content of chaga preparations

This is the weakest link and the main outstanding gap.

The study that directly addresses the question quantified betulin, betulinic acid and
inotodiol by HPLC-MS/MS in chaga from France, Ukraine and Canada, and across traditional
preparations — aqueous extract, infusion and decoction — reporting higher betulin and
betulinic acid in French material and higher inotodiol in Canadian
([Géry 2018](https://doi.org/10.1177/1534735418757912)) (not read in full). **The per-gram
concentrations and the fraction transferring into an infusion or decoction are in the full
text, which I could not open, and they are exactly the numbers the exposure calculation
needs.** Without them the paper cannot convert "a cup of chaga tea" into a dose. Flagging
this as the single highest-value missing quantity.

Two other sources quantify triterpenoids in chaga material but not in consumer
preparations. Mycelial cultures from *Betula pendula*, *Alnus glutinosa* and *Carpinus
betulus* hosts were assayed by RP-HPLC-DAD for betulin, betulinic acid, inotodiol,
lanosterol, ergosterol and ergosterol peroxide, with content depending on both host species
and medium, alongside cytotoxicity in HaCaT, BJ, HepG2, A375 and B16-F10 cells
([Sułkowska-Ziaja 2023](https://doi.org/10.3390/molecules28134907)) (not read in full) —
useful, but cultured mycelium is a different material from a wild conk. Submerged culture
with birch bark extract reached total steroid production of 225.5 ± 8.7 mg/L
([Wang 2014](https://doi.org/10.1016/j.jbiosc.2014.05.022)) (not read in full), which is a
fermentation yield, not a preparation content.

The consequence for the paper's framing is that "chaga" is not a defined exposure: content
varies by geographic origin, host tree, wild versus cultured material, and preparation
method, and the transfer fraction into water is unmeasured in anything I could open.

## Interaction signal worth recording

Betulinic acid is one of five pentacyclic triterpenoid acids identified as potent CYP3A
inhibitors, in work where *Styrax* extract at 100 mg/kg prolonged warfarin half-life
2.3-fold and raised warfarin AUC₀₋inf 2.7-fold in rats
([Zhang 2020](https://doi.org/10.1016/j.phymed.2020.153287)) (not read in full). The study
is about *Styrax*, not chaga, so it is not evidence that chaga inhibits CYP3A. It is
evidence that the compound class can, at exposures achieved from a plant extract, which is
worth one sentence in the discussion and no more.

## What this fixes for step 3

The quantities and nuisance factors below are what protocol step 1 requires, stated before
any potency value has been looked at.

**Estimand.** The comparison is between in-vitro cytotoxic potency and measured *animal*
plasma exposure. Human exposure is unmeasured for all three compounds, so either the
estimand is animal-only or an allometric scaling layer is introduced. **Recommendation: do
not scale.** Report animal exposures as measured and state that human exposure is
unmeasured. Confidence: high — scaling adds an unvalidated model on top of a question that
is answerable without it, and would make the headline number a property of the scaling
assumption.

**Compounds.** Betulinic acid and inotodiol in the exposure comparison; betulin in the
content analysis only. Confidence: high.

**Nuisance factors that can change the exposure figure:**

1. Reference route for bioavailability — intravenous versus intraperitoneal; these are not
   interchangeable and one paper in this set uses each.
2. Formulation — aqueous vehicle, surfactant suspension, microemulsion, nanoparticle,
   spray-dried microparticle. No study characterises a plain aqueous preparation.
3. Species and strain — CD-1, BALB/c and ICR mice; Sprague-Dawley and Wistar rats.
4. Route — oral, intraperitoneal, intravenous, endotracheal.
5. Free versus total drug, and the protein content of the in-vitro assay medium against the
   99.97–99.99% plasma binding of betulinic acid.
6. Analyte definition — whether alkaline hydrolysis was used, making the measurement total
   rather than free parent.
7. Disease state — triterpenoid kinetics shifted in immunosuppressed and liver-injured rats.
8. Chaga origin, host tree, wild versus cultured material, and preparation method.

**Free parameters that must get committed multiverse ranges before the multiverse runs:**
the potency summary statistic (median versus most-sensitive-line GI50), the protein-binding
correction (total, free, or a medium-protein-adjusted intermediate), and the exposure
reference (highest reported Cmax at any dose and route versus oral-only).

**A hypothesis, not a result.** The oral rat figure of 1.2 µg/mL total betulinic acid sits
close to published cytotoxic GI50 values in the low micromolar range, while the free
fraction is four orders of magnitude lower. Whether the comparison therefore comes out
attainable or unattainable depends entirely on the total-versus-free decision. That is the
reason the decision has to be pre-registered as co-primary with a committed range, and it
is stated here as a hypothesis so that it is on record as having been anticipated rather
than discovered after the fact.

## Coverage

Only the two inotodiol pharmacokinetic papers were read in full; every other citation here
rests on its abstract and is marked, which is why the betulinic acid serum Cmax, the chaga
per-gram contents and the absolute oral exposures from the formulation studies are reported
as missing rather than as values. No paper cited here is retracted or carries a correction or
expression of concern.
