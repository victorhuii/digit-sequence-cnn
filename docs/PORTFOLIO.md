# Digit Sequence CNN

Repository: https://github.com/victorhuii/digit-sequence-cnn

## Website description

A small CPU-compatible convolutional model that recognizes one to five digits in fixed MNIST image slots, with source-isolated evaluation.

![Measured results](assets/evaluation.png)

[SVG image](assets/evaluation.svg)

## Implementation contribution

Independent implementation inspired by Sajal Sharma’s portfolio. Convolution, ReLU, max pooling, shared digit/blank classification heads, dropout, cross-entropy, Adam, deterministic training and checkpoint selection. Train/validation source IDs are partitioned before composition; test uses the separate original MNIST test file. Metrics distinguish real digits from blank padding and require all five slots correct for exact-sequence success.

## Measured evidence

After 6 capped CPU epochs, validation-selected checkpoint test performance on 2,000 sequences: active-digit accuracy **97.44%**, all-slot accuracy **98.46%**, exact sequence accuracy **92.60%**. Model parameters: 78,779. Recorded total training/evaluation time: 68.3 seconds on the documented machine.

- Length 1: 96.71% exact accuracy (426 samples).
- Length 2: 94.86% exact accuracy (370 samples).
- Length 3: 93.06% exact accuracy (389 samples).
- Length 4: 88.09% exact accuracy (403 samples).
- Length 5: 90.29% exact accuracy (412 samples).

## Resume bullets

- Trained a compact CPU convolutional digit/blank classifier with source-image-separated MNIST sequence construction and validation-selected checkpoints.
- Measured 97.44% active-digit and 92.60% exact-sequence accuracy on 2,000 held-out fixed-slot synthetic sequences, with length-specific evaluation and explicit OCR limitations.

## Limits and attribution

Synthetic fixed-slot white-on-black MNIST compositions are much easier than arbitrary scene text. A shared CNN processes each slot; this is not a learned segmentation or unrestricted OCR system. Image-ID disjointness does not prove writer independence. One capped seed is evaluated without test-set tuning. Softmax scores are uncalibrated. The app rejects unsupported image dimensions rather than silently resizing arbitrary photos.

Independent implementation inspired by [Sajal Sharma’s digit-sequence notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/digit_recognition-mnist-sequence.ipynb), MIT. MNIST is credited to Yann LeCun, Corinna Cortes and Christopher Burges; cached IDX archives use the public CVDF mirror referenced by common MNIST tooling. [Official MNIST dataset interface documentation](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html). Dataset provenance/hashes are recorded; raw archives are not redistributed.

## Working hosted application

[Try the browser CNN](https://digit-sequence-cnn.pages.dev). Added local image upload/validation, a worker-based implementation of the full frozen convolution/pooling/classification network, model-integrity checks, and parity tests against PyTorch. The same predicted strings and raw probabilities within 0.0000005 were obtained on 14 reference inputs. The hosted page performs new inference rather than showing stored predictions. Original test-set accuracy claims are unchanged.
