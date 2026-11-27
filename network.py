import torch
from torch import nn
class SequenceCNN(nn.Module):
 def __init__(self):
  super().__init__();self.features=nn.Sequential(nn.Conv2d(1,12,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),nn.Conv2d(12,24,3,padding=1),nn.ReLU(),nn.MaxPool2d(2));self.head=nn.Sequential(nn.Flatten(),nn.Linear(24*7*7,64),nn.ReLU(),nn.Dropout(.15),nn.Linear(64,11))
 def forward(self,x):
  if x.ndim!=4 or tuple(x.shape[1:])!=(1,28,140):raise ValueError('Expected N x 1 x 28 x 140 strips')
  slots=x.unfold(3,28,28).permute(0,3,1,2,4).reshape(-1,1,28,28);return self.head(self.features(slots)).reshape(len(x),5,11)
