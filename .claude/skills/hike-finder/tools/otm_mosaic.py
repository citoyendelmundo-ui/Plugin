import sys,glob,os
from PIL import Image
d,z,out=sys.argv[1],sys.argv[2],sys.argv[3]
fs=glob.glob(f'{d}/{z}_*.png'); xs=sorted({int(f.split('_')[1]) for f in fs}); ys=sorted({int(f.split('_')[2][:-4]) for f in fs})
im=Image.new('RGB',(256*len(xs),256*len(ys)),'white')
for f in fs:
    x=int(f.split('_')[1]); y=int(f.split('_')[2][:-4])
    try: im.paste(Image.open(f).convert('RGB'),((x-xs[0])*256,(y-ys[0])*256))
    except Exception as e: print('bad',f)
im.save(out); print(im.size,xs[0],ys[0])
