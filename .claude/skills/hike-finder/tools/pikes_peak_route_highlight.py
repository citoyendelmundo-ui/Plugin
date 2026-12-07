import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im=Image.open('park16.png').convert('RGB'); a=np.asarray(im).astype(int)
dark=(a.max(axis=2)<95)
N=lambda pts:[(x+100,y) for x,y in pts]
S=lambda pts:[(x+150,y+1000) for x,y in pts]
segs=[
 (S([(148,390),(152,300),(148,210),(120,95)]),16),
 (N([(212,1100),(190,1050),(150,950),(120,850),(110,750),(95,680),(100,620),(120,580),(160,520),(210,460),(240,400),(280,310),(295,250)]),30),
 ([(395,250),(400,200),(412,160),(440,145),(490,138),(545,135)],14),
 (S([(795,780),(790,725),(835,705),(858,730),(835,700),(800,620),(785,560),(783,535),(770,545),(740,575),(690,555),(655,550),(620,560),(650,480),(680,420),(692,392)]),30),
 (S([(740,575),(745,640),(750,705),(785,720)]),30)]
mask=Image.new('L',im.size,0); d=ImageDraw.Draw(mask)
for P,w in segs: d.line(P,fill=255,width=w,joint='curve')
m=np.asarray(mask)>0
sel=np.asarray(Image.fromarray(((dark&m)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0
o=a.copy(); o[sel]=[230,40,20]
Image.fromarray(o.astype('uint8')).save('route_raw.png'); print(sel.sum())
