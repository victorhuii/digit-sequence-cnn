# Deployment

[Open the working application](https://digit-sequence-cnn.pages.dev). New example selections and uploaded strips are evaluated by the full frozen CNN in the browser. This is no longer a recorded-only report.

## Cloudflare Pages

- Root: repository root.
- Build: `python3 scripts/build_demo.py`.
- Output: `site`.
- Backend, database, API keys and training: none.

The numeric model, worker and ten existing composed examples are bundled. A visitor’s image stays on the device. The public model is about 315 KB of weights; no PyTorch installation or external inference service is loaded.

```sh
npm ci --ignore-scripts
npm test
python3 scripts/build_demo.py
python3 scripts/check_demo.py
npx wrangler pages deploy --force site --project-name digit-sequence-cnn --branch main
```

Direct-upload sites must be published again after changes. GitHub CI validates and packages the app without Cloudflare secrets. `--force` selects Pages rather than Wrangler’s automatic Workers migration.

## Refreshing the model

Use `scripts/export_browser.py --runtime PATH` only with the trusted existing local checkpoint and demo artifacts. This development export uses PyTorch and NumPy; normal builds do not. It creates numeric weights/metadata and reference fixtures without retraining, selecting a new checkpoint or rerunning the held-out evaluation. Commit those artifacts together. Raw IDX downloads and `.pt` files are not published.

## Checks and limits

The browser core matches PyTorch strings and probabilities within 0.0000005 on 14 reference inputs. Tests exercise the actual worker initialization, model hash, prediction/errors, the real form, changed examples, and invalid/oversized image headers before decompression. Existing Python preprocessing and HTTP tests remain.

Use opaque, unrotated 140×28 white-on-black PNG/JPEG strips under 1 MB. The five fixed slots and uncalibrated softmax scores do not support general OCR. Actual browser/device visual QA is separate from the DOM/worker/numerical checks.
