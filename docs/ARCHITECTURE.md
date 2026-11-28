# Architecture

CPU-trained fixed-slot MNIST sequence recognition with source-image isolation and length-specific evaluation.

## Data flow

```mermaid
flowchart TD
    n0["Original MNIST source-image split"]
    n1["Separate train validation test sequence composition"]
    n2["Shared convolution and pooling over five slots"]
    n3["Validation-selected local checkpoint"]
    n4["Test metrics and bounded image inference"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

## Source map

- [data.py](../data.py)
- [network.py](../network.py)
- [train.py](../train.py)
- [lab.py](../lab.py)
- [server.py](../server.py)
- [web/app.js](../web/app.js)

## Evidence and boundaries

97.44% active-digit and 92.60% exact-sequence accuracy on 2,000 synthetic held-out strips. Fixed-width synthetic compositions; no unrestricted scene-text or real-world OCR claim.

See [setup and recorded results](../README.md), [design choices](DECISIONS.md), and [portfolio notes](PORTFOLIO.md).

## Browser inference

The public `browser/weights.bin` and `browser/model.json` export the same frozen 78,779-parameter checkpoint as numeric float32 values. `browser/core.mjs` implements both convolutions, ReLU/pooling layers, dense heads and softmax. `browser/worker.mjs` verifies the weights digest and evaluates new inputs off the UI thread. `browser/images.mjs` checks PNG/JPEG dimensions before decoding, enforces the byte/shape limits and rejects transparency. No pickle, PyTorch runtime or raw MNIST archive is served.

The ten built-in strips are the existing composed MNIST demo examples; their source remains MNIST, credited in the original data documentation. They contain pixels and example truths, not stored model predictions. The classifier computes its output from the frozen weights every time.

Fourteen PyTorch-reference inputs include the ten composed examples plus blank, white, random and gradient strips. Strings match, and maximum raw probability difference is below 0.0000005. These are port-parity checks, not a new model-quality or generalization study. Original held-out metrics remain unchanged.
