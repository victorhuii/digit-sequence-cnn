import base64,io,json
from pathlib import Path
import numpy as np
from PIL import Image
import torch
from network import SequenceCNN
ROOT=Path(__file__).resolve().parent
def schema():return dict(title='Digit Sequence CNN',description='Read one to five MNIST-style digits in five fixed image slots.',notice='Synthetic MNIST strips, not general handwriting OCR. Upload only 140×28 grayscale white-on-black strips. Softmax scores are not calibrated probabilities.',fields=[dict(name='sample',label='Cached test example',type='select',options=[str(i) for i in range(10)],default='0'),dict(name='image',label='Optional 140×28 strip image',type='file',required=False)])
def decode_image(value):
 if not isinstance(value,str) or len(value)>1400000 or not value.startswith(('data:image/png;base64,','data:image/jpeg;base64,')):raise ValueError('Provide a small PNG/JPEG data URI')
 try:
  raw=base64.b64decode(value.split(',',1)[1],validate=True)
  with Image.open(io.BytesIO(raw)) as image:
   if image.size!=(140,28):raise ValueError('Image must be exactly 140×28 pixels')
   return np.asarray(image.convert('L')).copy()
 except Exception as e:raise ValueError('Invalid 140×28 PNG/JPEG image') from e
def action(payload):
 if set(payload)-{'sample','image'}:raise ValueError('Unexpected input field')
 checkpoint=ROOT/'runtime/best.pt'
 if not checkpoint.exists():raise ValueError('Fetch/train locally first: python data.py; python train.py')
 truth=None
 if payload.get('image'):image=decode_image(payload['image'])
 else:
  sample=payload.get('sample','0')
  if sample not in [str(i) for i in range(10)]:raise ValueError('Choose sample 0..9')
  with np.load(ROOT/'runtime/demo.npz',allow_pickle=False) as samples:image=samples['images'][int(sample)];truth=''.join(str(d) for d in samples['targets'][int(sample)] if d!=10)
 torch.set_num_threads(4);model=SequenceCNN();model.load_state_dict(torch.load(checkpoint,map_location='cpu',weights_only=True));model.eval()
 with torch.inference_mode():prob=model(torch.from_numpy(image[None,None].astype(np.float32)/255)).softmax(-1)[0];slots=prob.argmax(-1).tolist()
 return dict(sequence=''.join(str(x) for x in slots if x!=10),slots=['blank' if x==10 else str(x) for x in slots],slot_softmax=[round(float(x),4) for x in prob.max(-1).values],example_truth=truth,limitation='Fixed-slot MNIST composition; no general OCR or calibrated confidence claim.')
