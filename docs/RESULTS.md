# Recorded results

After 6 capped CPU epochs, validation-selected checkpoint test performance on 2,000 sequences: active-digit accuracy **97.44%**, all-slot accuracy **98.46%**, exact sequence accuracy **92.60%**. Model parameters: 78,779. Recorded total training/evaluation time: 68.3 seconds on the documented machine.

- Length 1: 96.71% exact accuracy (426 samples).
- Length 2: 94.86% exact accuracy (370 samples).
- Length 3: 93.06% exact accuracy (389 samples).
- Length 4: 88.09% exact accuracy (403 samples).
- Length 5: 90.29% exact accuracy (412 samples).

## Method and limits

Convolution, ReLU, max pooling, shared digit/blank classification heads, dropout, cross-entropy, Adam, deterministic training and checkpoint selection. Train/validation source IDs are partitioned before composition; test uses the separate original MNIST test file. Metrics distinguish real digits from blank padding and require all five slots correct for exact-sequence success.

Synthetic fixed-slot white-on-black MNIST compositions are much easier than arbitrary scene text. A shared CNN processes each slot; this is not a learned segmentation or unrestricted OCR system. Image-ID disjointness does not prove writer independence. One capped seed is evaluated without test-set tuning. Softmax scores are uncalibrated. The app rejects unsupported image dimensions rather than silently resizing arbitrary photos.

Full parameters, data identities and metrics are in [evaluation.json](evaluation.json).
