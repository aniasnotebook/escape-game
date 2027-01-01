"""Playable samples of four new puzzles. python3 build.py <out.html>"""
import base64,sys,os
R='/home/user/escape-game/img/';d=lambda f,t:f'data:image/{t};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
s=open(os.path.dirname(os.path.abspath(__file__))+'/page.html').read()
s=s.replace('@SCREW@',d('m/s0.webp','webp')).replace('@LAMP@',d('m/plamp.jpg','jpeg'))
open(sys.argv[1],'w').write(s);print(len(s)//1024,'KB')
