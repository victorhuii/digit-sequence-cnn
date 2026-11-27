import unittest
import numpy as np,torch
from data import source_split,compose
from network import SequenceCNN
from lab import decode_image
class Tests(unittest.TestCase):
 def test_source_split_precedes_composition(self):
  a,b=source_split(120,42);self.assertFalse(set(a)&set(b));x=np.zeros((120,28,28),np.uint8);y=np.arange(120)%10
  _,ta,used_a=compose(x,y,a,30,4);_,tb,used_b=compose(x,y,b,30,5);self.assertFalse(set(used_a)&set(used_b));self.assertTrue(np.all((ta!=10).sum(1)>=1))
 def test_convolution_shape_and_gradient(self):
  torch.set_num_threads(2);model=SequenceCNN();x=torch.zeros(2,1,28,140);out=model(x);self.assertEqual(tuple(out.shape),(2,5,11));out.sum().backward();self.assertIsNotNone(model.features[0].weight.grad)
  with self.assertRaises(ValueError):model(torch.zeros(1,1,28,28))
 def test_invalid_images(self):
  for s in ('not-image','data:image/png;base64,invalid','data:image/svg+xml;base64,AAAA'):
   with self.assertRaises(ValueError):decode_image(s)
