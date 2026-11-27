"""Regenerate figures from recorded evidence without retraining."""
from pathlib import Path
import json,numpy as np
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/portfolio-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.prop_cycle':plt.cycler(color=['#0F766E','#111827','#0F766E99']),'figure.facecolor':'#F8FAFC','axes.facecolor':'#F8FAFC','font.size':11})
def save(root,fig):
 for ext in ('png','svg'):fig.savefig(root/f'docs/assets/evaluation.{ext}',dpi=150,bbox_inches='tight')

root=Path(__file__).resolve().parent;r=json.loads((root/'docs/evaluation.json').read_text());fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained');h=r['history'];ax[0].plot([x['epoch'] for x in h],[x['validation']['exact_sequence_accuracy'] for x in h],marker='o');ax[0].set(title='Validation checkpoint selection',xlabel='Epoch',ylabel='Exact sequence accuracy',ylim=(0,1));by=r['test']['by_length'];ax[1].bar(list(by),[x['exact_accuracy'] for x in by.values()],color='#0F766E');ax[1].set(title='Held-out exact accuracy by length',xlabel='Digits',ylabel='Accuracy',ylim=(0,1));save(root,fig)
if (root/'runtime/figure.npz').exists():
 with np.load(root/'runtime/figure.npz') as d:
  fig,axes=plt.subplots(3,2,figsize=(10,4.4),layout='constrained')
  for i,axis in enumerate(axes.flat):
   axis.imshow(d['images'][i],cmap='gray',vmin=0,vmax=255);truth=''.join(str(x) for x in d['targets'][i] if x!=10);prediction=''.join(str(x) for x in d['predictions'][i] if x!=10);axis.set_title(f'Truth {truth} · prediction {prediction}',fontsize=10);axis.axis('off')
  fig.savefig(root/'docs/assets/examples.png',dpi=150)
