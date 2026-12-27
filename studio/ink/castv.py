"""the strip of the five guests: their belongings, cut from their own cards"""
import cv2,numpy as np
C={'v80':(50,340,400),'v20':(20,220,470),'v30':(170,200,390),'v60':(110,470,430),'v40':(70,280,420)}
cv2.imwrite('i2/v_cast_g.jpg',np.hstack([cv2.resize(cv2.resize(cv2.imread(f'i2/{n}_g.jpg'),(800,1340),interpolation=3)[y:y+s,x:x+s],(400,400),interpolation=3) for n,(x,y,s) in C.items()]),[1,90])
