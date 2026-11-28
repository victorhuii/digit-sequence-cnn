# Design choices

Digit Sequence CNN — implementation rationale and tradeoffs.

| Choice | Why it fits this project | Cost or boundary |
| --- | --- | --- |
| Split source images before composing sequences | Prevent the same handwritten source digit from leaking across image-ID splits. | Image-ID isolation is not writer-independent validation. |
| Shared small slot CNN and capped CPU training | Teach convolution, pooling and blank classification at a low local compute cost. | The layout is fixed-slot synthetic MNIST, not general OCR. |
| Report active-digit and exact-sequence metrics | Separate padding success from complete-string recognition. | One seeded run and softmax scores do not establish calibrated confidence. |

## Evidence and scope

97.44% active-digit and 92.60% exact-sequence accuracy on 2,000 synthetic held-out strips. Fixed-width synthetic compositions; no unrestricted scene-text or real-world OCR claim.

Ownership: **Independent educational study**. Attribution and source notices remain in the [README](../README.md).

See [architecture](ARCHITECTURE.md) and [portfolio notes](PORTFOLIO.md) for implementation details and existing evidence. This documentation update does not add a new benchmark or training run.

## Browser execution

A small worker-based JavaScript implementation avoids an inference server and a large runtime download. The exported weights are deliberately public numeric parameters; the trusted `.pt` checkpoint and raw IDX files stay local. Worker requests have IDs, errors and a deadline. PNG/JPEG dimensions are checked before decompression, and uploaded pixels stay on the device. The hosted upload contract explicitly requires opaque, unrotated strips.
