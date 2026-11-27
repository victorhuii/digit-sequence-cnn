# Digit Sequence CNN

Fixed-slot variable-length (1..5) MNIST sequence recognition, not general OCR. Split original 60,000 training-image IDs into 50,000 train / 10,000 validation before generating 12,000 training and 2,000 validation sequences. Use original 10,000 MNIST test images only for 2,000 test sequences. Seed 42, six CPU epochs, 128 batch size, Adam .001, 4 threads, deterministic algorithms, validation exact-sequence checkpoint selection. Shared convolution/pooling trunk over five 28x28 slots, dropout and shared 11-class head (digits+blank). Record actual digit accuracy excluding padding, all-slot accuracy, exact five-slot sequence accuracy and each length. Checkpoint/runtime data ignored. App supports ten cached test examples and exact 140x28 white-on-black PNG/JPEG strips; unknown real-world layouts explicitly unsupported.

## Acceptance

- Independent runnable local app, bounded inputs and explicit errors.
- Frozen evaluation choices, meaningful checks and recorded results.
- Source provenance, attribution, honest limits and portfolio Markdown/figures.
- Minimal off-white/navy/teal UI; no paid APIs or live services required after setup.
- Lightweight CI, separate Desktop/GitHub repo, lowercase milestone commits.
