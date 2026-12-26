import cv2,numpy as np
r=np.random.default_rng(3)
for k in'mtlp':
    I=cv2.imread(f'r/b{k}.png').astype('f4')[:,27:773]
    g=cv2.GaussianBlur(r.standard_normal(I.shape[:2]).astype('f4'),(0,0),.9);n=cv2.GaussianBlur(r.standard_normal(I.shape[:2]).astype('f4'),(0,0),9);I=I*(1+.020*g/g.std()+.022*n/n.std())[...,None]
    cv2.imwrite(f'i/b{k}.jpg',I.clip(0,255).astype('u1'),[1,88])
