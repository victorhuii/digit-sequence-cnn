import json,threading,unittest,urllib.request,urllib.error
from http.server import ThreadingHTTPServer
import server
class HttpTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.http=ThreadingHTTPServer(('127.0.0.1',0),server.Handler);cls.thread=threading.Thread(target=cls.http.serve_forever,daemon=True);cls.thread.start();cls.base='http://127.0.0.1:'+str(cls.http.server_port)
 @classmethod
 def tearDownClass(cls):cls.http.shutdown();cls.http.server_close();cls.thread.join()
 def test_interface_and_recorded_report(self):
  for path in ('/','/app.js','/style.css','/api/schema','/api/report'):
   with urllib.request.urlopen(self.base+path) as r:self.assertEqual(r.status,200)
 def test_paths_and_origin_are_rejected(self):
  for path in ('/../lab.py','/runtime/model.pkl','/not-found'):
   with self.assertRaises(urllib.error.HTTPError) as error:urllib.request.urlopen(self.base+path)
   self.assertEqual(error.exception.code,404);error.exception.close()
  req=urllib.request.Request(self.base+'/api/run',data=b'{}',headers={'Origin':'https://outside.invalid','Content-Type':'application/json'})
  with self.assertRaises(urllib.error.HTTPError) as error:urllib.request.urlopen(req)
  self.assertEqual(error.exception.code,403);error.exception.close()
 def test_invalid_json_and_shape(self):
  for body in (b'not-json',b'[]',b'{"value": NaN}'):
   req=urllib.request.Request(self.base+'/api/run',data=body,headers={'Content-Type':'application/json'})
   with self.assertRaises(urllib.error.HTTPError) as error:urllib.request.urlopen(req)
   self.assertEqual(error.exception.code,400);error.exception.close()
