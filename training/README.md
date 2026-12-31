# Local undertone training

No API or cloud inference is required. The current site has **no released, independently validated face-undertone model**. The bundled neural model is a separately labeled open-source experiment with cool/neutral/warm only; it is not a substitute for olive-aware training data.

1. Read `../dist/market-research.md` for dataset audit, rights/label limitations and proposed study protocol.
2. Collect consented facial color features through `training.html` after analyzing a photo on the main page in the same browser tab. Normal shoppers never choose their undertone.
3. Independent raters establish labels with calibrated references and settled physical swatches. The same person's repeats must use the same anonymous subject ID.
4. Combine exported `records` arrays in one JSON file. Do not mix in product swatches, synthetic portraits or AI-generated labels as verified ground truth.
5. Install `requirements.txt` in your environment if needed, then run:

   `python training/train.py --data verified-faces.json --output candidate-results`

The trainer refuses to train without adequate verified records. It creates `training-report.json` and an unreleased `undertone-model.candidate.json`. Validation and test subjects never overlap training subjects. Low-confidence predictions abstain. Proposed numeric release gates do not replace external blinded evaluation.

No real verified face-training examples were available in this session. `data-template.json` is deliberately empty. The recorded no-data run demonstrates refusal, not successful training.

The website's `undertone-features.js` implements the exact feature ordering and exported multinomial logistic inference. Only an explicitly reviewed artifact with matching schema and `releaseApproved: true` is accepted from `dist/undertone-model.json`. Do not set that flag merely to make a demo display an undertone.

The current protocol has eight combined classes. A future larger dataset can factor temperature and olive into separate heads; compare against this baseline using the same subject-held-out test set. If using pretrained image networks, audit weight and dataset licenses separately and export to an on-device runtime.
