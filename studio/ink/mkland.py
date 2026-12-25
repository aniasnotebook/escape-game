"""rugs in the manor's colours, and the small landscape that hangs over the commode"""
import sys,builtins;builtins.sys=sys;sys.argv=['x','noop']
s=open('study.py').read();i=s.rindex("globals()[sys.argv[1]]()");i=s.rindex('\n',0,i);g={'__name__':'study'};exec(compile(s[:i],'study.py','exec'),g);g['rug']('salonrug.png',1560,1180)
import cv2,numpy as np
I=cv2.imread('salonrug.png').astype('f4')/255;L=I@np.array([.114,.587,.299],'f4');B=cv2.GaussianBlur(L,(0,0),45);L=np.where((np.indices(L.shape)[1]>170)&(np.indices(L.shape)[1]<1390)&(np.indices(L.shape)[0]>170)&(np.indices(L.shape)[0]<1010),L-(B-.42)*.9,L)
K=np.array([[0,.03,.07,.05],[.18,.045,.13,.09],[.42,.06,.19,.13],[.52,.10,.24,.16],[.64,.62,.52,.28],[1,.90,.80,.50]],'f4')
Y,X=np.indices(L.shape);F=(X>205)&(X<L.shape[1]-205)&(Y>205)&(Y<L.shape[0]-205);A=np.stack([np.interp(L,K[:,0],K[:,c]) for c in(3,2,1)],-1)
L0=cv2.GaussianBlur(I@np.array([.114,.587,.299],'f4'),(0,0),1.0);K2=np.array([[0,.02,.06,.045],[.14,.03,.10,.07],[.24,.05,.16,.11],[.33,.55,.44,.20],[.55,.84,.70,.36],[1,.95,.85,.55]],'f4');B2=np.stack([np.interp(L0,K2[:,0],K2[:,c]) for c in(3,2,1)],-1)
cv2.imwrite('rugG.png',(np.where(F[...,None],A,B2)*255).clip(0,255).astype('u1'))
from PIL import Image,ImageDraw
import math
W,H=900,640;P=Image.new('RGB',(W,H),(236,196,132));d=ImageDraw.Draw(P)
for y in range(300):d.line((0,y,W,y),fill=(int(120+116*y/300),int(160+36*y/300),int(180-48*y/300)))
def hill(b,a,f,p,c):d.polygon([(0,H)]+[(x,b+a*math.sin(x/f+p)+a*.4*math.sin(x/f*2.3+p)) for x in range(0,W+9,9)]+[(W,H)],fill=c)
hill(300,26,150,.4,(120,150,140));hill(350,22,120,2,(84,124,92));hill(420,26,170,1,(58,100,66))
d.polygon([(330,H),(420,420),(455,418),(640,H)],fill=(214,190,140))
d.rectangle((560,330,700,430),fill=(226,206,170));d.polygon([(545,332),(715,332),(690,285),(570,285)],fill=(86,74,92))
for x in(575,610,645,680):d.rectangle((x-7,350,x+7,376),fill=(70,60,70));d.rectangle((x-7,392,x+7,418),fill=(70,60,70))
for k in range(9):d.rectangle((60+k*48,430+(k%2)*3,72+k*48,486),fill=(214,196,160))
d.rectangle((50,446,470,454),fill=(214,196,160))
hill(540,16,140,0,(44,78,50));P.save('land.png')
