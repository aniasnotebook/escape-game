"""cut.py SHEET : takes a sheet of inked parts apart. r/SHEET_cut.json = {name:[x,y,w,h] in pixels}, one transparent picture each -> cut/NAME.webp"""
import sys,json,cv2,numpy as np,os;from PIL import Image
sys.argv=[sys.argv[0]]+sys.argv[1:]
from inkbd import load
os.makedirs('cut',exist_ok=True)
for s in sys.argv[1:]:
    d=load(f'x/{s}.exr');ob=next(d[k] for k in d if k.startswith(('IndexOB','Object Index')));ob=ob if ob.ndim==2 else ob[...,0]
    I=cv2.imread(f'i2/{s}_g.jpg').astype('f4');h,w=I.shape[:2];m=cv2.resize(((ob>1.5)).astype('f4'),(w,h),interpolation=cv2.INTER_AREA)
    m2=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))),(0,0),.8);ring=np.clip(m2-cv2.erode(m,np.ones((2,2))),0,1)[...,None];ink=np.array([19,11,14],'f4')[None,None]
    C=I*(1-ring)+ink*ring
    for n,(x,y,cw,ch) in json.load(open(f'r/{s}_cut.json')).items():
        x,y,cw,ch=[round(v*w) for v in(x,y,cw,ch)];a=np.dstack([C[y:y+ch,x:x+cw,::-1],m2[y:y+ch,x:x+cw]*255]).clip(0,255).astype('u1');Image.fromarray(a,'RGBA').save(f'cut/{n}.webp',quality=88,method=6);print(n,a.shape[1::-1],os.path.getsize(f'cut/{n}.webp')//1000,'KB')
