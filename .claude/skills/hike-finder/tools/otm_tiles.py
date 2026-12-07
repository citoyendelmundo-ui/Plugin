import math,sys,subprocess,os
z=int(sys.argv[1]); S,W,N,E=map(float,sys.argv[2:6]); out=sys.argv[6]
def t(lat,lon):
    n=2**z; x=(lon+180)/360*n; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n; return int(x),int(y)
x0,y0=t(N,W); x1,y1=t(S,E); os.makedirs(out,exist_ok=True); s='abc'; i=0
for x in range(x0,x1+1):
  for y in range(y0,y1+1):
    f=f'{out}/{z}_{x}_{y}.png'
    if os.path.exists(f) and os.path.getsize(f)>1000: continue
    u=f'https://{s[i%3]}.tile.opentopomap.org/{z}/{x}/{y}.png'; i+=1
    r=subprocess.run(['curl','-sS','-m','40','-A','hike-finder personal map (claude code)','-o',f,'-w','%{http_code}',u],capture_output=True,text=True)
    print(x,y,r.stdout,r.stderr.strip()[:80])
print('range',x0,x1,y0,y1)
