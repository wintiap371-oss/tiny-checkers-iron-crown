import os,json,urllib.request as q
U=os.environ['MAKEFUN_ENV_URL']
V=[7,9,12,7,3,8,5,3,6,8,11,6,9,14,11,9,12,17,14,12,15,20,17,15,18,23,20,18,21,26,23,21]
N=['abcdefgh'[2*(i%4)+(i//4&1)]+str(i//4+1) for i in range(32)]
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1)
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=c+dc
  if 0<=a<8 and 0<=b<8:
   t=a*4+(b-(a&1))//2;S[i].append((t,dr))
   d=r+2*dr;e=c+2*dc
   if 0<=d<8 and 0<=e<8:J[i].append((t,d*4+(e-(d&1))//2,dr))
def P(p,d):
 try:
  r=q.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
  return json.loads(q.urlopen(r,timeout=8).read())
 except Exception:return{}
def jp(b,i,p,s,a):
 o=[]
 for m,l,dr in J[i]:
  if b[m]*s<0 and not b[l] and(abs(p)==2 or dr==s):
   n=b[:];n[i]=0;n[m]=0;n[l]=p
   if abs(p)<2 and l//4==(7 if s>0 else 0):n[l]=2*s;o.append(a+(l,))
   else:
    x=jp(n,l,p,s,a+(l,));o+=x or[a+(l,)]
 return o
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jp(b,i,p,s,(i,))
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for t,dr in S[i]:
    if not b[t] and(abs(p)==2 or dr==s):m.append((i,t))
 return m
def ev(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;c=2*(i%4)+(i//4&1);k=4 if c in(3,4) else 0
   if p==1:t+=100+V[i]
   elif p==2:t+=200+k
   elif p==-1:t-=100+V[31-i]
   else:t-=200+k
 return t+t*(24-n)//32
def ap(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  ra=a//4;rz=z//4
  if abs(rz-ra)==2:
   ca=2*(a%4)+(ra&1);cz=2*(z%4)+(rz&1);rm=(ra+rz)//2;cm=(ca+cz)//2;n[rm*4+(cm-(rm&1))//2]=0
 r=m[-1]//4;n[m[-1]]=2*s if abs(p)<2 and r==(7 if s>0 else 0) else p
 return n
TT={};ND=[0];CAP=16000;TN=[0]
class X(Exception):pass
def qs(b,s,al,be,q):
 ND[0]+=1;TN[0]+=1
 if ND[0]>CAP:raise X
 u=s*ev(b)
 if q<=0:
  if u>=be:return be
  return u if u>al else al
 cp=[];mo=0
 for m in gn(b,s):
  mo+=1
  if abs(m[1]//4-m[0]//4)==2:cp.append(m)
 u+=3*mo
 if u>=be:return be
 if u>al:al=u
 for m in cp:
  v=-qs(ap(b,m,s),-s,-be,-al,q-1)
  if v>al:al=v
  if al>=be:break
 return al
def sr(b,s,d,al,be):
 ND[0]+=1;TN[0]+=1
 if ND[0]>CAP:raise X
 if d<=0:return qs(b,s,al,be,10)
 k=(tuple(b),s);e=TT.get(k)
 if e and e[1]>=d:return e[0]
 ms=gn(b,s)
 if not ms:return-10000-d
 ms.sort(key=lambda m:(-abs(m[1]//4-m[0]//4),-len(m)))
 if e and e[2] in ms:ms.remove(e[2]);ms.insert(0,e[2])
 bv=-10**9;bm=ms[0]
 for m in ms:
  v=-sr(ap(b,m,s),-s,d-1,-be,-al)
  if v>bv:bv=v;bm=m
  if bv>al:al=bv
  if al>=be:break
 TT[k]=(bv,d,bm)
 return bv
def best(b,s):
 global CAP
 if TN[0]>16000000:CAP=6000
 ms=gn(b,s)
 if len(ms)<2:return ms[0] if ms else None
 TT.clear();bm=ms[0]
 for d in range(1,13):
  ND[0]=0
  try:
   al=-10**9;bv=ms[0];sc=[]
   for m in ms:
    v=-sr(ap(b,m,s),-s,d-1,-10**9,-al)
    sc.append((v,m))
    if v>al:al=v;bv=m
   bm=bv;ms=[m for v,m in sorted(sc,reverse=True)]
  except X:
   if d==1:bm=max(ms,key=lambda m:s*ev(ap(b,m,s)))
   break
 return bm
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  ps,sd,_=g['position'].split()
  b=[M[c] for c in ps];s=1 if sd=='b' else -1
  try:mv=best(b,s)
  except Exception:mv=None
  lg=g.get('legal_moves') or[]
  ms=''.join(N[i] for i in mv) if mv else None
  if ms not in lg:ms=lg[0] if lg else None
  if not ms:P('/resign',{'game':g['game']});break
  g=P('/move',{'game':g['game'],'move':ms})
