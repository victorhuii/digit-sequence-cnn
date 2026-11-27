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
