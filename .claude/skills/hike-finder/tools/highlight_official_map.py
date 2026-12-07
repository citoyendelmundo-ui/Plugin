import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src,out=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(int)
r,g,b=a[...,0],a[...,1],a[...,2]
brown=(r>80)&(r<135)&(g>35)&(g<95)&(b<60)&(r-g>25)
# drop solid icon fills: local density
from numpy.lib.stride_tricks import sliding_window_view as sw
pad=np.pad(brown,4); dens=sw(pad,(9,9)).mean(axis=(2,3))
thin=brown&(dens<0.45)
OX=150
segs={
 'old_immigrant':('poly',[(40,90),(300,90),(300,355),(40,355)]),
 'bluff':('line',[(280,108),(400,118),(520,106),(700,110),(850,155),(955,186)]),
 'old_wagon':('line',[(470,335),(500,282),(560,262),(640,276),(720,300),(790,305),(850,250),(910,214),(955,190)]),
 'sand_cave':('line',[(560,455),(620,450),(700,430),(760,440),(820,458),(840,420),(900,388),(950,330),(975,292)]),
 'little_sand':('poly',[(930,280),(1045,280),(1045,485),(930,485)]),
}
mask=Image.new('L',im.size,0); d=ImageDraw.Draw(mask)
for k,(t,pts) in segs.items():
    P=[(x+OX,y) for x,y in pts]
    if t=='poly': d.polygon(P,fill=255)
    else: d.line(P,fill=255,width=44,joint='curve')
m=np.asarray(mask)>0
sel=Image.fromarray(((thin&m)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
s=np.asarray(sel)>0
o=a.copy(); o[s]=[230,40,20]
Image.fromarray(o.astype('uint8')).save(out)
print(s.sum())
