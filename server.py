"""Local-only bounded JSON API and static interface; no remote model downloads."""
import argparse,json,mimetypes
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit
from lab import schema,action
ROOT=Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def json(self,status,payload):
  data=json.dumps(payload,allow_nan=False).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
 def do_GET(self):
  url=urlsplit(self.path).path
  try:
   if url=='/api/schema':return self.json(200,schema())
   if url=='/api/report':return self.json(200,json.loads((ROOT/'docs/evaluation.json').read_text()))
   target=(ROOT/('web/index.html' if url=='/' else 'web/'+url[1:] if url in ('/app.js','/style.css') else url.lstrip('/'))).resolve()
   if not (target.is_relative_to(ROOT/'web') or target.is_relative_to(ROOT/'docs')) or not target.is_file():return self.json(404,dict(error='Not found'))
   data=target.read_bytes();self.send_response(200);self.send_header('Content-Type',mimetypes.guess_type(target.name)[0] or 'application/octet-stream');self.send_header('Content-Length',str(len(data)));self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(data)
  except (ValueError,OSError) as error:self.json(400,dict(error=str(error)))
 def do_POST(self):
  if self.path!='/api/run':return self.json(404,dict(error='Not found'))
  try:
   origin=self.headers.get('Origin');expected='http://'+self.headers.get('Host','')
   if origin and origin!=expected:return self.json(403,dict(error='Cross-origin requests are not accepted'))
   size=int(self.headers.get('Content-Length','0'))
   if not 0<size<=1500000:return self.json(413,dict(error='Invalid or oversized request'))
   payload=json.loads(self.rfile.read(size),parse_constant=lambda value:(_ for _ in ()).throw(ValueError('Nonfinite JSON value')))
   if not isinstance(payload,dict):raise ValueError('Expected JSON object')
   self.json(200,action(payload))
  except (ValueError,TypeError,OSError,KeyError) as error:self.json(400,dict(error=str(error)))
def main():
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8782);a=p.parse_args();server=ThreadingHTTPServer(('127.0.0.1',a.port),Handler);print(f'http://127.0.0.1:{server.server_port}',flush=True)
 try:server.serve_forever()
 except KeyboardInterrupt:pass
 finally:server.server_close()
if __name__=='__main__':main()
