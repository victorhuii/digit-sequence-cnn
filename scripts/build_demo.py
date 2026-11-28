"""Package the working browser app; never train or load serialized Python models."""
from pathlib import Path
import json,shutil
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'site';out.mkdir(exist_ok=True)
# Only explicitly public browser assets and published evaluation evidence are packaged.
for p in (ROOT/'browser').iterdir():
 if p.is_file() and p.suffix in ('.html','.css','.mjs','.json','.bin'):shutil.copyfile(p,out/p.name)
report=json.loads((ROOT/'docs/evaluation.json').read_text());(out/'docs').mkdir(exist_ok=True)
shutil.copyfile(ROOT/'docs/evaluation.json',out/'docs/evaluation.json')
figure=report.get('figure','').lstrip('/')
if figure:
 source=ROOT/figure;destination=out/figure;destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,destination)
(out/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Not found</title><h1>Page not found</h1><a href="./">Open the application</a></html>')
(out/'_headers').write_text("""/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' blob: data:; worker-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Cache-Control: public, max-age=0, must-revalidate
""")
# Remove obsolete files from the former report-only package; never touch source/runtime.
allowed={p.name for p in (ROOT/'browser').iterdir() if p.is_file()}|{'docs','404.html','_headers'}
for p in out.iterdir():
 if p.is_file() and p.name not in allowed:p.unlink()
for p in out.rglob('*'):
 if p.is_file():
  assert p.stat().st_size<=25*1024*1024,p
  assert p.suffix not in ('.pkl','.pt','.sqlite','.db','.env'),p
print('Built working browser application: site')
