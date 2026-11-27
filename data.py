import gzip,hashlib,json,struct,urllib.request
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
FILES=['train-images-idx3-ubyte.gz','train-labels-idx1-ubyte.gz','t10k-images-idx3-ubyte.gz','t10k-labels-idx1-ubyte.gz']
def fetch():
 root=ROOT/'runtime/mnist';root.mkdir(parents=True,exist_ok=True);manifest={}
 for name in FILES:
  path=root/name;url='https://storage.googleapis.com/cvdf-datasets/mnist/'+name
  if not path.exists():path.write_bytes(urllib.request.urlopen(url,timeout=45).read())
  manifest[name]=dict(url=url,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
 (root/'source.json').write_text(json.dumps(dict(files=manifest,cached_at_utc=datetime.now(timezone.utc).isoformat()),indent=2))
def images(name):
 raw=gzip.decompress((ROOT/'runtime/mnist'/name).read_bytes());magic,n,h,w=struct.unpack('>IIII',raw[:16])
 if magic!=2051 or (h,w)!=(28,28) or len(raw)!=16+n*784:raise ValueError('Invalid IDX image structure')
 return np.frombuffer(raw,dtype=np.uint8,offset=16).reshape(n,28,28).copy()
def labels(name):
 raw=gzip.decompress((ROOT/'runtime/mnist'/name).read_bytes());magic,n=struct.unpack('>II',raw[:8]);a=np.frombuffer(raw,dtype=np.uint8,offset=8).copy()
 if magic!=2049 or len(a)!=n or (a>9).any():raise ValueError('Invalid IDX labels')
 return a
def source_split(n=60000,seed=42):
 if n<2:raise ValueError('Insufficient source images')
 order=np.random.default_rng(seed).permutation(n);cut=int(n*5/6);return order[:cut],order[cut:]
def compose(x,y,pool,count,seed):
 rng=np.random.default_rng(seed);out=np.zeros((count,28,140),np.uint8);targets=np.full((count,5),10,np.int64);used=[]
 for i in range(count):
  length=int(rng.integers(1,6));ids=rng.choice(pool,length,replace=True);used.extend(ids.tolist())
  for j,index in enumerate(ids):out[i,:,j*28:(j+1)*28]=x[index];targets[i,j]=y[index]
 return out,targets,np.unique(used)
if __name__=='__main__':fetch()
