# python head_check.py base.mov : lowest head-top y (px, 1080x1920) over sampled frames; the top card must end above it
import sys,subprocess,tempfile,glob,numpy as np
from rembg import remove,new_session
from PIL import Image
d=tempfile.mkdtemp();subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf','fps=1/3,scale=270:480',d+'/f_%03d.png'],check=True)
s=new_session('u2net_human_seg');tops=[]
for f in sorted(glob.glob(d+'/f_*.png')):
    m=np.array(remove(Image.open(f),session=s,only_mask=True))>128
    c=m.sum(0);x0=int(np.argmax(c));rows=np.nonzero(m[:,max(0,x0-45):x0+45].sum(1)>8)[0]
    if len(rows): tops.append(int(rows.min()*4))
print('min head top',min(tops),'frames',len(tops))
