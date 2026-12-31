# Shade Studio testing release 0.3

Date: November 15, 2026. This release is ready for functional and controlled product testing. It does not certify complete catalogue coverage or validated olive-aware undertone detection.

## Test sequence

1. Open the shade library and choose a product/shade you already know fits. The reference is product-specific; do not substitute the same code from another formula.
2. Choose a destination brand. Inspect undertone, published color direction, depth, formula, measurement source and missing evidence separately. A description-only candidate has no Delta E; a digital Delta E is not an on-skin accuracy percentage.
3. Add up to three products to the comparison table. Review size, price basis, source dates, coverage, finish, skin-type claims and unknowns. A brand claim is not independent compatibility evidence.
4. For photo testing, capture bare skin in indirect daylight without flash, filters or makeup. The face and skin models run locally, followed automatically by the experimental three-class undertone model. It cannot determine olive; unsteady or weak predictions abstain.
5. Add a second photo under the same conditions. The prototype rejects repeat differences above 5 Delta E. A small difference does not establish correct illumination or identity, and this engineering threshold is not a clinical accuracy boundary.
6. Compare physical settled jaw/neck swatches in randomized order if possible. Keep product purpose separate: foundation, spot concealer and brightening concealer are different tasks. Record consistent assessment intervals and more than one light source/day.
7. Use the testing hub to record exact product/shade, outcome, lighting, assessment interval and optional anonymous notes. The physical-test attestation is required. Do not enter fabricated physical outcomes to test the form.
8. Export test records deliberately. No face image or test record is uploaded automatically. Test feedback is not automatically promoted into model labels or verified database equivalencies.

## What was checked in software

- Skin sampling rejects hair, facial features, low-confidence segmentation, boundaries and extreme lighting; exactly one face required.
- Model inference runs locally. It abstains using provisional score/margin/stability checks, and never claims calibrated accuracy.
- Published color directions distinguish rosy/pink, golden/yellow, olive/green and other directions without assuming brand codes share meanings.
- A reference with conflicting known undertone is not silently declared an equivalent. Missing labels remain explicit.
- Photo variation is displayed as a range over observed regions/repeat captures; it is not a statistical confidence interval.
- A sample of 321 exported candidates was recomputed with the runtime engine and agreed on eligibility and numeric color distance.
- Unique IDs, foreign keys, source links and database relational load were checked. SQL was loaded using SQLite compatibility rules; actual PostgreSQL execution remains unverified.
- Website catalogue counts agree with the exported database.
- The UI was exercised for known-shade matching, product comparison, required test attestation, automatic local inference and same-photo repeatability.

## Master-prompt acceptance state

Implemented: all 20 brand identities; relational products/shades/offers/metrics/sources/evidence/matches tables; CSV, JSON, SQL and Excel exports; original and normalized fields; source-linked explanations; photo and known-shade paths; formula comparison; missing-data and per-brand reports; local inference and test logging.

Verified selector joins this release: Haus Labs Triclone Skin Tech Foundation 51/51 labels; Kosas Revealer Concealer 38/38 labels. These counts apply to these products only and do not certify either whole brand.

Still unfulfilled: complete live-assortment reconciliation across all 20 brands, complete shade measurements and formula metadata, a commercially audited olive-aware training set, independent face-undertone accuracy and controlled on-skin compatibility. Existing snapshots show missing data, and earlier direct product page retrieval was rate-limited. No data was fabricated to close these gaps.

## Evaluation design

Report foundation outcome agreement separately from undertone-label accuracy and cosmetic-style preference. Split model datasets by participant, keeping all repeats/augmentations together. Include olive/hybrid undertones across depth groups and new cameras/lighting/sites. Use independent raters, calibrated references and settled physical swatches for labels, track disagreements, and keep a blinded holdout.

Metrics should include per-class errors, worst subgroup performance, repeatability, abstention coverage, ranking top-k outcomes, formula mismatches, and calibration. Do not pool voluntary self-selected tester feedback into a population-wide accuracy claim.

The current three-class model is a pretrained open-source experiment, not a newly trained or validated production undertone model. No paid inference API is used. A reliable training dataset and real-world tests remain necessary to fulfill the strongest accuracy requirements.
