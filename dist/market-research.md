# Shade Studio: market, open-source AI, and $3.99 economics

Research date: 15 November 2026. Scope: primary-source competitor review, open-source source-code/model inspection, local smoke tests, and a technical/business recommendation. This is desk research, not a representative consumer survey, an audited market-size estimate, a legal opinion, or a validated accuracy study. Competitor performance statements remain vendor claims. No competitor accounts were purchased and no developers or customers were contacted.

## Decision

A private, cross-brand, one-time-purchase makeup comparison utility is technically possible with **zero paid inference API calls**. That does not establish perfect recommendations, validated undertone detection, universal product coverage, zero operating costs, or 100% profit margin.

Recommended positioning: **“Your private makeup comparison studio: local analysis, source-linked shade options, category previews, and a saved color passport.”** Do not market the current prototype as identifying the exact shade for everyone or objectively selecting the best-looking makeup. Those promises exceed the evidence.

The critical asset is a reliable dataset and evaluation process, not a larger chat model. Keep undertone detection a core development objective. Use open-source candidates for testing and bootstrapping; do not silently replace independent expert labels with guesses.

## Competitor landscape

| Offering | Evidence from the provider | Competitive implication |
|---|---|---|
| Findation | Starts from foundation shades the shopper already uses to find alternatives across products. | A new shade translator needs better convenience, evidence, or privacy—not just a matching list. [Source](https://findation.com/about_us) |
| Sephora Colour iQ | Sephora describes its in-store service as free in its global impact report. | A paid consumer tool competes with subsidized retailer advice. Differentiate across retailers and at home. [Source](https://www.inside-sephora.com/sites/default/files/2025-06/SEPHORA_Global%20Impact%20Report%20-%20accessible_0.pdf) |
| Ulta GLAMlab | Retailer-hosted virtual beauty experience. | Try-on alone is already a shopping feature. Catalogue independence and saved comparisons matter. [Source](https://www.ulta.com/discover/glamlab) |
| ModiFace | Retail-partner virtual makeup, foundation sorting, layered looks and finish rendering. | Rendering quality and product material data are major competitive barriers. Its public claims are not evidence of our accuracy. [Source](https://modiface.com/makeup-vto) |
| Perfect Corp / YouCam | Makeup analysis, shade finding, and previews across complexion, lips, eyes and cheeks. | Broad category coverage already exists. A local-only, inexpensive utility needs a focused advantage. [Business](https://www.perfectcorp.com/business/showcase/content/ai-makeup-analysis), [consumer](https://www.perfectcorp.com/consumer/apps/ymk/) |
| Revieve | Brand/retailer makeup advice, inspiration-to-product discovery, personalized recommendations and try-on. | Screenshot-to-shopping is not an uncontested niche. Neutral cross-brand explanations are a possible distinction. [Source](https://www.revieve.com/solutions/makeup-advisor) |
| DCYPHER | Uses scanning to create custom complexion products; offers shade adjustments/guarantee. | Controls the physical product, unlike an independent screenshot matcher. Product outcomes cannot be inferred from scan marketing. [Source](https://dcypher.com/) |
| Dressika | Free app with in-app purchases; photo color analysis and makeup/hair style features. | Seasonal palettes are an existing consumer category. Do not equate seasonal color theory with measured foundation fit. [App listing](https://apps.apple.com/us/app/color-analysis-dressika/id1536745174) |
| Colorwise / My Best Colors | Personal palette and shopping-oriented color tools; free/core offerings advertised. | Users have low-cost alternatives. A paid version should offer durable utility such as export and cross-brand comparisons. [Source](https://link.colorwise.me/mybestcolors) |
| ShadeMatch | Advertises scanning, shade translation, shopping and saved scans. | Direct overlap with the proposed feature set. Its claimed accuracy was not independently verified in this research. [Source](https://shadematch.app/) |

Exact localized competitor subscription/IAP prices and enterprise contracts were not established consistently; they are deliberately not invented. No conversion uplift, retention, revenue or total-addressable-market figure is assumed from marketing material.

## Customer and product opportunity

Potential early users: shoppers changing foundation brands; people comparing shades outside one retailer; people who avoid uploading face photos; shoppers wanting to save favorite lip/cheek colors; and people buying occasional beauty tools without subscriptions. These are hypotheses requiring interviews and purchase tests.

The hardest segments include olive/hybrid undertones, deep complexions with limited catalogue coverage, variable daylight, skin redness, tanning, pigmented lips, facial hair and heavy makeup. Do not promise strong performance in these groups without measured subgroup results.

A useful $3.99 package could include unlimited local scans, source-linked catalogue comparisons, ten product-purpose modes, category-specific approximate previews, saved shades, and downloadable color passports. Separate physical matching (foundation/spot concealer) from aesthetic exploration (lipstick, blush, eyeshadow). Preference is not an objective correctness label.

A selfie cannot establish ingredient tolerance, skin sensitivity, product longevity, oxidation, transfer resistance, oil control, lash length or the suitability of primer/setting spray. Nails require a different image/task. Current palette colors are illustrative, not actual product SKUs. The existing product catalogue is complexion-focused and incomplete: 20 brands, 129 product lines, 2,578 shade records and 337 official digital colors; no laboratory measurements. Broader colored-product recommendations require real, source-verified product records and finish/opacity metadata.

## What the accuracy literature supports

Illumination assessment is relevant: a beauty-recommendation paper identifies bad lighting as a cause of misleading facial features and proposes automated capture guidance. This supports adding checks, not claiming our simple checks reproduce the paper's model. [Afshar et al.](https://arxiv.org/abs/2309.04022)

A foundation-color study uses color-checker calibration before supervised prediction. Uncalibrated HEX from a screenshot and a selfie is not equivalent to that workflow. Calibration should be investigated with a known reference target; arbitrary gray-world correction can erase true color and must be evaluated rather than blindly applied. [Mao et al.](https://arxiv.org/abs/2407.05553)

Research on foundation rendering uses optical blending approximations rather than merely pasting an RGB color. Our feathered Lab tint remains a visualization; it does not implement or validate that physical model. [Pang et al.](https://arxiv.org/abs/2507.07333)

## Open-source audit: what can actually be used

Search covered Hugging Face model/dataset APIs, public repositories, dataset cards, source demos, and research papers. Public availability does not independently establish commercial rights, consent, good labels, subject-disjoint evaluation or fit for this application.

| Candidate | What was verified | Decision |
|---|---|---|
| [Salvatore7262/undertone-detector](https://huggingface.co/Salvatore7262/undertone-detector) | README metadata declares MIT; downloadable H5 and 8,879,804-byte TFLite weights; source demo supplies class order cool/neutral/warm, 224×224 RGB divided by 255. Pinned revision `c37547948f62467daa341867fa0e6563876d064f`. | Strongest immediately runnable candidate found. Experimental use only: no documented training source, independent benchmark, demographic coverage, olive class or complete license text. Included attribution/notice; commercial release still needs provenance review. |
| [Roboflow Undertone Classification](https://universe.roboflow.com/undertone/undertone-classification) | Public page declares CC BY 4.0; three classes; 408 source images listed. Version 1 has 980 augmented examples with 858 train/81 valid/41 test and contrast/hue augmentation. A model overview surfaced 63% accuracy, not independently reproduced. | Potential training starter after an image/label/rights audit. Dataset export requires the site's download flow; weights/data were not acquired via a bypass or paid inference service. No olive or verified subject split. [Version details](https://universe.roboflow.com/undertone/undertone-classification/dataset/1) |
| [ToneStyle](https://github.com/ajiteshshuklaa/ToneStyle) | MIT code; MobileNetV2 training script plus tabular voting model. Inspected table labels are light/medium/dark; undertone-related demo claims do not establish a verified undertone benchmark. | Useful implementation reference, not a validated olive/undertone replacement. Do not equate depth labels with undertone. |
| [Nushiro/undertone-dataset](https://huggingface.co/datasets/Nushiro/undertone-dataset) | Public zip found; no dataset card/license metadata in API response. | Not adopted for commercial training without clear rights and label provenance. |
| [leastsquares/undertone](https://huggingface.co/datasets/leastsquares/undertone) | Contains Whisper/audio model artifacts. | Search false positive; not skin data. |
| [AVRA](https://github.com/tisya-j/avra-skin-match) | Colour-analysis/recommendation code and foundation CSVs; no repository license detected. | Reference only pending permission; not imported or relabeled as our trained model. |
| [DAST](https://github.com/dasec/DAST-SkinTone-database), [STW](https://github.com/vitorpmh/STW), [MSKCC](https://api.isic-archive.com/doi/mskcc-skin-tone-labeling-dataset/) | Skin-tone/depth or clinical-color resources, not a verified eight-class facial makeup-undertone dataset. | Useful research context, not interchangeable ground truth. Underlying dataset terms vary. |
| [Facial undertone ResNet50 paper](https://journal.idnns.org/index.php/jiscode/article/view/35) | Reports 89.3% ResNet50 and 68.3% MobileNetV2 accuracy on its own data. No downloadable validated weight artifact was established from its page. | Evidence of a research approach, not a transferable accuracy guarantee for our users. |

CC BY 4.0 permits commercial sharing/adaptation with required attribution; the license itself notes that privacy/publicity or other rights can remain relevant. A dataset's public license claim does not establish that every photo was appropriately sourced. [License](https://creativecommons.org/licenses/by/4.0/)

### Tests actually run

1. Digital-shade baseline: 251 unique RGB+label examples after collapsing duplicate colors, five represented classes, 12 product groups. Leave-one-product-out agreement: **55.38%**. This is digital-label agreement, not face accuracy. It is intentionally not used to set undertone.
2. Open-source TFLite candidate: loaded locally using TensorFlow Lite, with verified input `[1,224,224,3]` float32 and output `[1,3]` float32. On a public sample portrait, the top class stayed Warm through ±10% brightness probes, with top raw scores around 0.54–0.57. No true undertone label exists for this sample; this is not an accuracy test.
3. Uniform gray and synthetic color patches also produce class outputs. This demonstrates why an arbitrary image must not receive a confident recommendation simply because the classifier returns numbers. The app requires a real face/skin sample before running its experimental browser model.
4. The browser WASM runtime was verified after correcting its asset path. On the masked public sample, the experimental model returned Neutral consistently through three brightness probes. The unmasked Python demo returned Warm: preprocessing changes the result. This is evidence against claiming robust undertone accuracy, not an accuracy score.
5. The website masks hair/features before experimental inference. That differs from the uploader demo and therefore adds an unvalidated preprocessing/domain shift. The experimental result is displayed separately and does not filter product recommendations.

No face-trained model was trained from independent expert labels in this session: none were available with adequate provenance. No accuracy number was manufactured from synthetic subjects, product artwork, or training-set evaluation.

## Training path with zero per-scan inference charges

The supplied training tools run on a local CPU and export a tiny browser-readable classifier. A lightweight regional-color classifier is an auditable starting baseline; compare it with a fine-tuned mobile vision network only when sufficient labeled images exist. A larger network is not automatically more accurate or more robust.

Label temperature and olive axes with an explicit protocol. Include cool, neutral-cool, neutral, neutral-warm, warm, cool-olive, neutral-olive and warm-olive. Treat disputed/insufficient-evidence labels as abstentions. Do not derive these labels from ethnicity, depth, hair, vein colors, an LLM, or a threshold that the model is then evaluated against.

For a pilot, seek at least 30 distinct participants to exercise the training workflow; for serious development, propose 300+ participants with repeated sessions/devices, deliberate depth/olive coverage, and learning-curve measurement. These are planning targets, not scientifically sufficient sample-size claims. A formal sample-size design depends on target error and subgroup coverage.

Two independent qualified raters should assess calibrated reference captures and settled physical product swatches, then reconcile disagreements. Store consent and rights records separately from anonymous feature IDs. The data lab exports features locally, not photos. Features can still be personal data; do not collect them silently.

Group splits by person before any augmentation: roughly 60% train, 20% validation, 20% held-out test. Keep every session/augmentation of one person together. Hold out devices/sites for external tests. Never score on the same faces used to fit the model. Validate olive separately from temperature; track depth groups, devices, lighting, masking errors, low-confidence coverage and retake rate.

The supplied trainer reports per-class precision/recall, macro F1, confusion matrix, accepted-set accuracy, coverage and subgroup accuracy. It chooses an abstention threshold on validation data. Proposed engineering release checks include all classes present, adequate class counts, macro F1 ≥0.80, accepted-set accuracy ≥0.90, and coverage ≥0.60. These are product goals, not achieved results or universal scientific standards. Candidate exports are marked unreleased even if numeric gates pass; independent blinded settled-swatch testing is still required.

## $3.99 unit economics

**Zero inference cost is not 100% margin.** At US standard domestic-card Stripe pricing of 2.9% + $0.30, a $3.99 payment leaves about **$3.57**, or **89.6% of revenue**, before hosting, taxes, refunds, disputes, support, acquisition and development. At 1,000 purchases: $3,990 gross; approximately $415.71 payment fees; $3,574.29 remaining. [Stripe pricing](https://stripe.com/pricing)

An eligible Apple Small Business Program sale at a 15% commission leaves $3.3915 before other costs, subject to program and storefront terms. That is not the same payment channel as the direct-web example. [Apple program](https://developer.apple.com/app-store/small-business-program/)

Illustrative direct-web scenarios at 1,000 purchases—not vendor quotes or forecasts:

| Assumptions | Remaining contribution before tax/development |
|---|---:|
| Stripe only, zero additional costs assumed | $3,574.29 |
| Plus $100 hosting/support reserve | $3,474.29 |
| Plus $100 reserve and $1 acquisition cost per buyer | $2,474.29 |
| Plus $100 reserve and $3 acquisition cost per buyer | $474.29 |

A $3.99 lifetime product has limited room for paid acquisition and indefinite human support. Prefer organic discovery, creator demonstrations, a free preview, and a clearly scoped one-time unlock. Catalogue updates and compatibility maintenance continue after purchase. First-party local processing reduces paid compute, but model delivery consumes bandwidth. The experimental undertone file alone is about 8.9 MB: 1,000 uncached downloads are roughly 8.9 GB, before segmentation/runtime assets. Actual hosting terms are not assumed to be permanently free.

No payment processing or entitlement enforcement was built in this update. The existing Site remains owner-private. Do not describe the prototype as a finished retail launch.

## Validation before selling an accuracy claim

Interview 15–20 shoppers from the target groups, then run a permission-based price/utility test. Those counts are proposed discovery work, not completed research. Test whether customers value a private cross-brand comparison enough to pay when retailer tools exist.

Measure foundation outcomes with blinded settled jaw/neck swatches, multiple light sources, repeat scans, photographed/physical wear checks and subgroup reporting. For colored cosmetics, compare user preference against baseline palettes; do not report preference agreement as objective biological correctness. Test preview boundaries and latency on representative low-end phones, not only a desktop browser.

Ship an accuracy claim only after a held-out evaluation supports it. Until then use “experimental undertone estimate,” “digital color comparison,” and “illustrative style palette.” A truthful $3.99 utility can be useful; an unsupported “exact match for any makeup” promise is not justified by the current evidence.
