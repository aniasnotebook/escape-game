"""the graded picture of card 52, taken down to night like card 47: python3 night52.py"""
from PIL import Image
import numpy as np
p='i2/k52_g.jpg';a=np.asarray(Image.open(p).convert('RGB')).astype(float)/255
g=a.mean(2,keepdims=True);b=a*np.array([.60,.62,.70]);sky=(a[...,2:]>a[...,:1]*1.5)&(a[...,2:]>.45);b=np.where(sky,a*np.array([.36,.40,.52]),b);top=np.arange(a.shape[0])[:,None,None]<a.shape[0]*.40;b=np.where((g>.93)&top,a*.88,b)
Image.fromarray((b.clip(0,1)*255).astype('uint8')).save(p,quality=93)
