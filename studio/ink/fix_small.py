"""two touches by hand: the menu on the floor has four dishes, so four lines; and no stray chair foot at the edge of the painter's sketch.
python3 fix_small.py  (once, after v10 or v93 is drawn again)"""
import cv2,numpy as np,sys
def v10(a):
    h,w=a.shape[:2];m=np.zeros((h,w),'u1');q=[(505,533),(750,440),(790,470),(535,592)];cv2.fillPoly(m,[np.array([[(.78+x/1.246/900*.2)*w,(.67+y/1.246/674*.09)*h] for x,y in q],'i4')],255)
    return cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)
def v93(b):
    h,w=b.shape[:2];X=lambda x:int((.7+x/700*.25)*w);Y=lambda y:int((.48+y/842*.18)*h);x0,x1,y0,y1=X(355),X(625),Y(105),Y(600);dx,dy=X(545)-X(355),Y(275)-Y(105)
    o=b.astype('f4');src=o[y0+dy:y1+dy,x0-dx:x1-dx];paper=np.median(o[Y(300):Y(700),X(640):X(690)].reshape(-1,3),0)
    t=np.linspace(355,625,x1-x0);f=np.clip((600-t)/150,0,1)[None,:,None];new=src*f+(paper+(src-src.mean((0,1)))*.15)*(1-f)
    yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype('f4');k=12*w/1100;m=np.clip(np.minimum.reduce([xx/k,(x1-x0-1-xx)/k,yy/(2*k),(y1-y0-1-yy)/k]),0,1)[...,None]
    o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-m)+new*m;return o.clip(0,255).astype('u1')
if __name__=='__main__':
    for n,f in(('v10',v10),('v93',v93)):p=f'/home/user/escape-game/img/{n}.jpg';r=f(cv2.imread(sys.argv[1]+f'/{n}.jpg' if len(sys.argv)>1 else p));cv2.imwrite(p,r,[1,88]);cv2.imwrite(f'hd/{n}.jpg',r,[1,88])
