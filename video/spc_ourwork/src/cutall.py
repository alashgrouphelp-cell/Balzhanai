import sys,time
sys.path.insert(0,'.')
from matte import matte
from PIL import Image, ImageFilter
S='/tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit'
fr=list(range(1,103))+list(range(1050,1209))
t0=time.time()
for i in fr:
    im=Image.open(f'{S}/spcframes/{i:04d}.png').convert('RGB'); m=matte(im)
    im.putalpha(m); im.save(f'{S}/cutframes/{i:04d}.png',compress_level=1)
print('done',len(fr),time.time()-t0)
