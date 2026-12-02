import os,json,urllib.request as u
K=300;B=6000;M=100000
A=[0,3,6,10,15,21,28,40]
P=[0]*64;G=[0]*64
for s in range(64):
 r,f=s>>3,s&7;P[s]=A[r]+(4 if 2<=f<=5 else 0)+(6 if r==0 else 0);G[s]=32-2*(abs(2*f-7)+abs(2*r-7))
def b(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
D=((1,-1),(1,1),(-1,-1),(-1,1))
def E(k,z):return D if k else D[:2] if z==0 else D[2:]
def C(s,r,f,k,z,W,p,o,u):
 for a,d in E(k,z):
  t,v=r+2*a,f+2*d
  if 0<=t<8 and 0<=v<8:
   n=(r+a)*8+f+d;l=t*8+v
   if (W[2-2*z]|W[3-2*z])>>n&1 and not (W[0]|W[1]|W[2]|W[3])>>l&1:
    X=list(W);Y=1<<s;Z=1<<n;V=1<<l
    X[2-2*z+((W[3-2*z]>>n)&1)]&=~Z
    j=2*z+k;X[j]&=~Y;X[j+(0 if k or (z==0 and t<7) or (z==1 and t>0) else 1)]|=V
    p.append(l);w=u+(K if (W[3-2*z]>>n)&1 else 100)
    if k==0 and ((z==0 and t==7) or (z==1 and t==0)):o.append((tuple(p),X,w))
    else:
     q=len(o);C(l,t,v,k,z,X,p,o,w)
     if len(o)==q:o.append((tuple(p),X,w))
    p.pop()
def V(W,z):
 o=[];e=W[2-2*z]|W[3-2*z];c=W[0]|W[1]|W[2]|W[3]
 for k in (0,1):
  for s in b(W[2*z+k]):
   r,f=s>>3,s&7
   for a,d in E(k,z):
    t,v=r+a,f+d
    if 0<=t<8 and 0<=v<8:
     l=t*8+v
     if not c>>l&1:
      X=list(W);Y=1<<s;Z=1<<l;j=2*z+k;X[j]&=~Y;X[j+(0 if k or (z==0 and t<7) or (z==1 and t>0) else 1)]|=Z
      o.append(((s,l),X,0))
 return o
def g(W,z):
 o=[]
 for k in (0,1):
  for s in b(W[2*z+k]):
   C(s,s>>3,s&7,k,z,W,[s],o,0)
 if o:return o,1
 return V(W,z),0
def e(W,z):
 n1,n2,n3,n4=W[0].bit_count(),W[1].bit_count(),W[2].bit_count(),W[3].bit_count()
 s=(n1-n3)*100+(n2-n4)*K
 for q in b(W[0]):s+=P[q]
 for q in b(W[2]):s-=P[(7-(q>>3))*8+(q&7)]
 for q in b(W[1]):s+=G[q]
 for q in b(W[3]):s-=G[q]
 o=W[0]|W[1]|W[2]|W[3];i=0x0101010101010101;j=0x8080808080808080;h=(1<<64)-1
 u=((((W[0]&~i)<<7|(W[0]&~j)<<9)&h&~o)).bit_count()
 v=((((W[2]&~j)>>7|(W[2]&~i)>>9)&h&~o)).bit_count()
 s+=(u-v)*3
 if n1+n2+n3+n4<=12:
  m=(n1-n3)*100+(n2-n4)*K
  s+=(12-n1-n2-n3-n4)*(3 if m>0 else -3 if m<0 else 0)
 return s if z==0 else -s
T={};N=[0]
class X(Exception):pass
def R(m,c,t):
 return sorted(m,key=lambda v:-(100000*(v[0]==t)+v[2]))
def Q(W,z,a,be,pl):
 N[0]+=1
 if N[0]>B:raise X
 c=[]
 for k in (0,1):
  for s in b(W[2*z+k]):C(s,s>>3,s&7,k,z,W,[s],c,0)
 if not c:
  if not V(W,z):return -M+pl
  v=e(W,z)
  return be if v>=be else max(a,v)
 v=e(W,z)
 if v>=be:return be
 if v>a:a=v
 if pl>28:return a
 for m in R(c,1,None):
  v=-Q(m[1],1-z,-be,-a,pl+1)
  if v>=be:return be
  if v>a:a=v
 return a
def S(W,z,d,a,be,pl):
 N[0]+=1
 if N[0]>B:raise X
 if d<=0:return Q(W,z,a,be,pl)
 y=(W[0],W[1],W[2],W[3],z,d);n=T.get(y);t=None
 if n:
  f,v,t=n
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 m,c=g(W,z)
 if not m:return -M+pl
 m=R(m,c,t);w=-M;j=m[0][0];a0=a
 for x in m:
  v=-S(x[1],1-z,d-1,-be,-a,pl+1)
  if v>w:w=v;j=x[0]
  if w>a:a=w
  if a>=be:break
 if len(T)>300000:T.clear()
 T[y]=(1 if w>=be else 2 if w<=a0 else 0,w,j)
 return w
def F(W,z):
 m,c=g(W,z)
 if not m:return None
 if len(m)==1:return m[0][0]
 n=m[0][0];d=2
 try:
  while d<=14:
   N[0]=0;m=sorted(m,key=lambda v:0 if v[0]==n else 1);a=-M
   for x in m:
    v=-S(x[1],1-z,d-1,-M,-a,1)
    if v>a:a=v;n=x[0]
   d+=1
 except X:pass
 return n
J={}
for s in range(64):
 r,f=s>>3,s&7
 if (r+f)%2==0:J[s]=chr(97+f)+str(r+1)
def P2(s):
 t=s.split();W=[0,0,0,0]
 for i,ch in enumerate(t[0]):
  r,k=i//4,i%4;f=2*k+(r&1);q=1<<(r*8+f)
  if ch=='b':W[0]|=q
  elif ch=='B':W[1]|=q
  elif ch=='w':W[2]|=q
  elif ch=='W':W[3]|=q
 return W,0 if t[1]=='b' else 1
Y={'Content-Type':'application/json'}
def post(url,obj):
 q=u.Request(url,data=json.dumps(obj).encode(),headers=Y)
 with u.urlopen(q,timeout=30) as r:return json.load(r)
def main():
 v=os.environ['MAKEFUN_ENV_URL']
 while True:
  j=post(v+'/game',{})
  if j.get('status')=='done':return
  if j.get('status')!='your_move':continue
  W,z=P2(j['position']);m=F(W,z)
  if m is None:post(v+'/resign',{'game':j['game']});continue
  s=''.join(J[x] for x in m);l=j.get('legal_moves') or []
  if l and s not in l:s=l[0]
  post(v+'/move',{'game':j['game'],'move':s})
if __name__=='__main__':main()
