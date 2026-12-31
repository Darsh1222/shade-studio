# Shade Studio

Private, browser-based makeup shade comparisons from a selfie and a screenshot of shade options.

This repository contains the latest deployed source snapshot, including relative shading compensation, ranking-sensitivity checks, a saturation alternative in the shortlist, Fenty Eaze Drop product context, and split-screen tint previews.

Live site: https://shade-studio.stormyskunk129.chatgpt.site/

## Run locally

Requires Node.js 20 or newer. No npm dependencies or API keys are required.

```sh
npm start
```

Open http://127.0.0.1:4173. Use `PORT=8080 npm start` to change the port. Internet access is required for first-use MediaPipe, Tesseract, TensorFlow libraries, and fonts loaded from external CDNs. Facial images are processed in the browser rather than sent to an analysis API.

```sh
npm test
```

The checks cover skin and feature exclusion, dark-skin eligibility, channel averaging, product/undertone compatibility rules, lighting abstention, local feature schemas, style palettes, and preview color math. These functional checks do not establish real-world makeup matching accuracy.

## Project layout

- `dist/`: deployable static website, local catalogue and experimental model assets.
- `scripts/serve.mjs`: local development server.
- `scripts/build-local-model.mjs`: rebuilds the experimental digital-swatch reference model; it does not train a validated face detector.
- `training/`: consented, expert-labeled facial-feature training pipeline and empty input template.
- `tests/`: executable functional checks.

Deploy the contents of `dist/` to a static host. Preserve JavaScript, JSON and WebAssembly MIME types. Host on HTTPS for browser features. The existing ChatGPT Sites project remains managed separately; its project identifier and local environment files are excluded from this copy.

## Accuracy and unfinished work

**Complete automatic undertone detection is unfinished.** The bundled neural model supports experimental cool/neutral/warm suggestions, lacks an olive class, and has no independent face-accuracy validation. Its suggestions do not control undertone exclusions. Olive variants are represented in published product metadata; that does not mean olive undertone can be reliably detected from a selfie.

Relative shading compensation and color probes assess digital-image sensitivity. They do not recover true skin reflectance or correct arbitrary white balance. Screenshots depict product artwork, not measured settled makeup on skin. Tint previews and their opacity presets are illustrative. Product coverage and physical color measurements remain incomplete.

The rejected olive-aware swatch experiment and personal diagnostic images are not included. Follow `training/README.md` for the requirements for a future face-trained model. Do not set release approval flags just to display an undertone.

## Data and third-party assets

See `THIRD_PARTY_NOTICES.md` and `dist/models/NOTICE.txt`. Catalogue entries preserve source provenance where available. No license is granted here for third-party brand data or model training images beyond the relevant rights holders' terms.

## Snapshot provenance

Application source copied from deployed commit `58b8d736b7ba1747444b869003ec66cc8f697f03` (v12 runtime update). Repository setup documentation, the local server, and portable tests were added for this standalone GitHub copy. The original hosted site's repository was left intact.
