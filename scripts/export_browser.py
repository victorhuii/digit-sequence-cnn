"""Export frozen CNN numbers and composed demo examples; never retrain."""
import argparse,hashlib,json,sys
from pathlib import Path
import numpy as np,torch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from network import SequenceCNN
p=argparse.ArgumentParser();p.add_argument('--runtime',type=Path,default=ROOT/'runtime');a=p.parse_args()
torch.set_num_threads(2);model=SequenceCNN();checkpoint=a.runtime/'best.pt';model.load_state_dict(torch.load(checkpoint,map_location='cpu',weights_only=True));model.eval()
layers={};parts=[];offset=0
for name,value in model.state_dict().items():
 array=value.detach().numpy().astype('<f4');raw=array.tobytes();layers[name]=dict(shape=list(array.shape),offset=offset,count=array.size);parts.append(raw);offset+=len(raw)
weights=b''.join(parts);(ROOT/'browser/weights.bin').write_bytes(weights)
metadata=dict(format=1,layers=layers,source_sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest(),weights_sha256=hashlib.sha256(weights).hexdigest(),parameters=sum(p.numel() for p in model.parameters()),scope='Same frozen fixed-slot MNIST CNN, five 28x28 slots, input grayscale/255; dropout disabled for inference.')
(ROOT/'browser/model.json').write_text(json.dumps(metadata,indent=2)+'\n')
with np.load(a.runtime/'demo.npz',allow_pickle=False) as d:images=d['images'].copy();targets=d['targets'].copy()
examples=[dict(pixels=x.ravel().tolist(),truth=''.join(str(int(t)) for t in y if t!=10)) for x,y in zip(images[:10],targets[:10])]
(ROOT/'browser/examples.json').write_text(json.dumps(examples,separators=(',',':'))+'\n')
rng=np.random.default_rng(271828);extra=np.stack([np.zeros((28,140),np.uint8),np.full((28,140),255,np.uint8),rng.integers(0,256,(28,140),dtype=np.uint8),np.tile(np.arange(140,dtype=np.uint8),(28,1))])
x=np.concatenate([images[:10],extra]);
with torch.inference_mode():prob=model(torch.from_numpy(x[:,None].astype(np.float32)/255)).softmax(-1).numpy()
cases=[dict(pixels=image.ravel().tolist(),probabilities=p.tolist(),sequence=''.join(str(int(v)) for v in p.argmax(-1) if v!=10)) for image,p in zip(x,prob)]
(ROOT/'browser_tests/parity.json').write_text(json.dumps(dict(source_sha256=metadata['source_sha256'],cases=cases),separators=(',',':'))+'\n')
print('Exported',metadata['parameters'],'frozen parameters and',len(cases),'PyTorch parity inputs; no retraining')
