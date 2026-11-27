import hashlib,json,platform,time
from pathlib import Path
import numpy as np,torch
from torch.utils.data import DataLoader,TensorDataset
from network import SequenceCNN
from data import ROOT,images,labels,source_split,compose

def tensor(a):return torch.from_numpy(a[:,None].astype(np.float32)/255)
def evaluate(model,x,y):
 model.eval();prediction=[]
 with torch.inference_mode():
  for b in DataLoader(TensorDataset(x),batch_size=256):prediction.append(model(b[0]).argmax(-1).numpy())
 p=np.concatenate(prediction);active=y!=10;exact=np.all(p==y,axis=1);length=active.sum(1)
 return dict(digit_accuracy=float((p[active]==y[active]).mean()),all_slot_accuracy=float((p==y).mean()),exact_sequence_accuracy=float(exact.mean()),by_length={str(n):dict(count=int((length==n).sum()),exact_accuracy=float(exact[length==n].mean())) for n in range(1,6)}),p

def main():
 if (ROOT/'runtime/evaluation-ledger.json').exists():raise SystemExit('Evaluation exists; preserve this run and use a disclosed separate checkout for replication.')
 started=time.monotonic();torch.set_num_threads(4);torch.manual_seed(42);torch.use_deterministic_algorithms(True)
 raw=images('train-images-idx3-ubyte.gz');target=labels('train-labels-idx1-ubyte.gz');train_ids,val_ids=source_split();assert not set(train_ids)&set(val_ids)
 train_x,train_y,used=compose(raw,target,train_ids,12000,42);val_x,val_y,val_used=compose(raw,target,val_ids,2000,43);assert not set(used)&set(val_used)
 tx=tensor(train_x);vx=tensor(val_x);model=SequenceCNN();optimizer=torch.optim.Adam(model.parameters(),lr=.001);loader=DataLoader(TensorDataset(tx,torch.from_numpy(train_y)),batch_size=128,shuffle=True,generator=torch.Generator().manual_seed(42));history=[];best=-1
 for epoch in range(6):
  model.train();loss_sum=0
  for bx,by in loader:
   optimizer.zero_grad();logits=model(bx);loss=torch.nn.functional.cross_entropy(logits.reshape(-1,11),by.reshape(-1));loss.backward();optimizer.step();loss_sum+=float(loss.detach())*len(bx)
  validation,_=evaluate(model,vx,val_y);history.append(dict(epoch=epoch+1,loss=loss_sum/len(tx),validation=validation));print(history[-1],flush=True)
  if validation['exact_sequence_accuracy']>best:best=validation['exact_sequence_accuracy'];torch.save(model.state_dict(),ROOT/'runtime/best.pt')
 model.load_state_dict(torch.load(ROOT/'runtime/best.pt',weights_only=True,map_location='cpu'));test_raw=images('t10k-images-idx3-ubyte.gz');test_labels=labels('t10k-labels-idx1-ubyte.gz');test_x,test_y,test_used=compose(test_raw,test_labels,np.arange(len(test_raw)),2000,44)
 (ROOT/'runtime/evaluation-ledger.json').write_text(json.dumps(dict(seed=42,selected_validation_exact=best,source_split='train/validation source IDs partitioned before sequence generation; test from separate original MNIST test file')))
 test,pred=evaluate(model,tensor(test_x),test_y);np.savez_compressed(ROOT/'runtime/demo.npz',images=test_x[:10],targets=test_y[:10]);np.savez_compressed(ROOT/'runtime/figure.npz',images=test_x[:6],targets=test_y[:6],predictions=pred[:6])
 r=dict(summary=f"Fixed-slot test: digit accuracy {test['digit_accuracy']:.1%}; exact sequence accuracy {test['exact_sequence_accuracy']:.1%} across 2,000 sequences.",table=[['Measure','Test result'],['Active-digit accuracy',f"{test['digit_accuracy']:.2%}"],['All-slot accuracy',f"{test['all_slot_accuracy']:.2%}"],['Exact sequence accuracy',f"{test['exact_sequence_accuracy']:.2%}"]],figure='/docs/assets/evaluation.png',environment=dict(python=platform.python_version(),torch=torch.__version__,numpy=np.__version__,device='cpu',threads=4),source=json.loads((ROOT/'runtime/mnist/source.json').read_text()),seed=42,train_sequences=12000,validation_sequences=2000,test_sequences=2000,epochs=6,parameters=sum(p.numel() for p in model.parameters()),history=history,test=test,source_split=dict(train_pool=50000,validation_pool=10000,test_pool=10000,training_ids_sha256=hashlib.sha256(train_ids.tobytes()).hexdigest(),validation_ids_sha256=hashlib.sha256(val_ids.tobytes()).hexdigest(),used_train_sources=len(used),used_validation_sources=len(val_used),used_test_sources=len(test_used),cross_split_train_image_overlap=0),elapsed_seconds=time.monotonic()-started,limitations=['Synthetic fixed-width MNIST slots, not arbitrary real-world OCR.','Image-ID separation does not establish writer-independent or out-of-domain generalization.','Scores are from one deterministic seed and capped CPU training; no hyperparameter search or prospective claim.'])
 (ROOT/'docs/evaluation.json').write_text(json.dumps(r,indent=2)+'\n');print(r['test'])
if __name__=='__main__':main()
