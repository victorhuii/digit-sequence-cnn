# Digit Sequence CNN

<!-- project-navigation:start -->
[Architecture](docs/ARCHITECTURE.md) · [Design choices](docs/DECISIONS.md) · [Portfolio](docs/PORTFOLIO.md) · [Demo and deployment](docs/DEPLOYMENT.md) · [Open app](https://digit-sequence-cnn.pages.dev)
<!-- project-navigation:end -->

A small CPU-compatible convolutional model that recognizes one to five digits in fixed MNIST image slots, with source-isolated evaluation.

## Use online

[Open the working CNN app](https://digit-sequence-cnn.pages.dev). Choose an example or upload an opaque 140×28 PNG/JPEG strip. The same frozen network runs in a browser worker; no Python installation, backend or paid API is needed. Arbitrary photos remain unsupported.

## Run locally

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python server.py --port 8782
```

Open http://127.0.0.1:8782. Setup/training commands below are explicit; the server never trains or downloads on startup. Model artifacts are trusted local files only, never downloaded pickles.

## Fetch and train once

```sh
python data.py
python train.py
```

Six CPU epochs; no GPU required. Model checkpoint and ten local demo examples stay in ignored runtime/. A ledger prevents accidental repeat final evaluations. Training starts from scratch only when explicitly requested by this command, never when opening the app.

## Learning concepts

Convolution, ReLU, max pooling, shared digit/blank classification heads, dropout, cross-entropy, Adam, deterministic training and checkpoint selection. Train/validation source IDs are partitioned before composition; test uses the separate original MNIST test file. Metrics distinguish real digits from blank padding and require all five slots correct for exact-sequence success.

## Recorded results

After 6 capped CPU epochs, validation-selected checkpoint test performance on 2,000 sequences: active-digit accuracy **97.44%**, all-slot accuracy **98.46%**, exact sequence accuracy **92.60%**. Model parameters: 78,779. Recorded total training/evaluation time: 68.3 seconds on the documented machine.

- Length 1: 96.71% exact accuracy (426 samples).
- Length 2: 94.86% exact accuracy (370 samples).
- Length 3: 93.06% exact accuracy (389 samples).
- Length 4: 88.09% exact accuracy (403 samples).
- Length 5: 90.29% exact accuracy (412 samples).

![Recorded evaluation figure](docs/assets/evaluation.png)

## Data and attribution

Independent implementation inspired by [Sajal Sharma’s digit-sequence notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/digit_recognition-mnist-sequence.ipynb), MIT. MNIST is credited to Yann LeCun, Corinna Cortes and Christopher Burges; cached IDX archives use the public CVDF mirror referenced by common MNIST tooling. [Official MNIST dataset interface documentation](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html). Dataset provenance/hashes are recorded; raw archives are not redistributed.

Synthetic fixed-slot white-on-black MNIST compositions are much easier than arbitrary scene text. A shared CNN processes each slot; this is not a learned segmentation or unrestricted OCR system. Image-ID disjointness does not prove writer independence. One capped seed is evaluated without test-set tuning. Softmax scores are uncalibrated. The app rejects unsupported image dimensions rather than silently resizing arbitrary photos.

See [full results](docs/RESULTS.md), [machine-readable evaluation](docs/evaluation.json), [portfolio copy](docs/PORTFOLIO.md), [scope](PROJECT_SCOPE.md), and [attribution](ATTRIBUTION.md).

## Checks

```sh
python -m unittest discover -s tests -v
node --check web/app.js
```

CI checks numerical/input behavior and real local HTTP routes. Raw data and local artifacts stay under ignored `runtime/`. The figure is generated from recorded evaluation, not a browser screenshot. Browser visual verification, when unavailable, is not claimed.

## Actual generated test examples

![MNIST test strips with labels and predictions](docs/assets/examples.png)

## Regenerate figures

```sh
python plot.py
```

Uses the recorded aggregate evaluation, without fetching data or retraining. Optional CNN example strips require the local training-produced fixture.
