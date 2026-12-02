# v2b PVS/TT/QS
import os,json,urllib.request as q
E=os.environ['MAKEFUN_ENV_URL']
def P(a,b):
 r=q.Request(E+a,data=json.dumps(b).encode(),headers={'content-type':'application/json'});return json.load(q.urlopen(r))
N=12000;M=100000;K=200
A=[0]*32;C=[0]*32;S=[[-1]*4 for _ in range(32)];J=[[0]*4 for _ in range(32)];V=[[-1]*32 for _ in range(32)]
for s in range(32):
 r,f=s//4,(s&3)*2+(s//4&1);A[s]=3*r+4*(r==0)+2*(2<=f<=5);C[s]=int(6-abs(3.5-r)-abs(3.5-f))
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[s][d]=x*4+y//2;x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8:J[s][d]=(x2*4+y2//2,x*4+y//2);V[s][x2*4+y2//2]=x*4+y//2
def O(n):
 f=ord(n[0])-97;r=int(n[1])-1;return r*4+f//2
def W(s):
 r,f=s//4,(s&3)*2+(s//4&1);return chr(97+f)+str(r+1)
def F(p):
 f=p.split();B=[0,0,0,0]
 for i,c in enumerate(f[0]):
  if c=='b':B[0]|=1<<i
  elif c=='B':B[1]|=1<<i
  elif c=='w':B[2]|=1<<i
  elif c=='W':B[3]|=1<<i
 return B,0 if f[1]=='b' else 1,int(f[2])
def G(B,t):
 m=B[t*2];k=B[t*2+1];o=B[(1-t)*2]|B[(1-t)*2+1];c=B[0]|B[1]|B[2]|B[3]
 w=((0,1),(2,3))[t];n=7*(1-t);R=[]
 z=m|k
 while z:
  l=z&-z;s=l.bit_length()-1;z^=l;g=(k>>s)&1;d=(0,1,2,3) if g else w;SK=[(s,(s,),c,o)]
  while SK:
   u,ph,e,v=SK.pop();f=0
   for a in d:
    j=J[u][a]
    if j:
     x,y=j
     if not (e>>x)&1 and (v>>y)&1:
      f=1;PH=ph+(x,)
      if not g and x//4==n:R.append(PH)
      else:SK.append((x,PH,e^(1<<u)^(1<<y)^(1<<x),v^(1<<y)))
   if not f and len(ph)>1:R.append(ph)
 if R:return R
 z=m|k
 while z:
  l=z&-z;s=l.bit_length()-1;z^=l;g=(k>>s)&1
  for a in ((0,1,2,3) if g else w):
   x=S[s][a]
   if x>=0 and not (c>>x)&1:R.append((s,x))
 return R
def Y(B,t,h):
 NB=B[:];a,b=h[0],h[-1];g=(B[t*2+1]>>a)&1;NB[t*2+g]^=1<<a;o=1-t
 for x,y in zip(h,h[1:]):
  v=V[x][y]
  if v>=0:
   if (NB[o*2]>>v)&1:NB[o*2]^=1<<v
   else:NB[o*2+1]^=1<<v
 r=b//4
 if not g and ((t==0 and r==7) or (t==1 and r==0)):NB[t*2+1]|=1<<b
 else:NB[t*2+g]|=1<<b
 return NB
def H(h):return abs(h[1]//4-h[0]//4)==2
def L(B):
 s=0
 for i in range(4):
  m=B[i];v=100 if i%2==0 else K;T=A if i%2==0 else C
  while m:
   l=m&-m;x=l.bit_length()-1;m^=l;s+=(v+T[x]) if i<2 else -(v+T[31-x])
 return s
class Z(Exception):pass
U=0;TT={};KL={};HI={}
def D(B,t,a,b,y,n):
 global U
 U+=1
 if U>=N:raise Z
 if n>=40:return 0
 v=L(B) if t==0 else -L(B)
 if v>=b:return b
 if v>a:a=v
 z=G(B,t)
 if not z:return -M+y
 c=[h for h in z if H(h)]
 if not c:return a
 for h in c:
  w=-D(Y(B,t,h),1-t,-b,-a,y+1,0)
  if w>=b:return b
  if w>a:a=w
 return a
def R(B,t,d,a,b,y,n):
 global U
 U+=1
 if U>=N:raise Z
 if n>=40:return 0
 e=(B[0],B[1],B[2],B[3],t);o=TT.get(e);g=None
 if o and o[0]>=d:
  g=o[3]
  if o[1]==0:return o[2]
  if o[1]==1 and o[2]>=b:return o[2]
  if o[1]==2 and o[2]<=a:return o[2]
 z=G(B,t)
 if not z:return -M+y
 if d<=0:return D(B,t,a,b,y,n)
 def k(h):
  s=1000000 if h==g else 0
  if H(h):
   v=0
   for x,z in zip(h,h[1:]):
    q=V[x][z]
    if q>=0:v+=K if (B[(1-t)*2+1]>>q)&1 else 100
   s+=10000+v
  l=KL.get(y)
  if l and h in l:s+=5000
  return -(s+HI.get((h[0],h[-1]),0))
 z.sort(key=k);f=None;a0=a
 for i,h in enumerate(z):
  B2=Y(B,t,h);n2=0 if H(h) else n+1
  if i==0:w=-R(B2,1-t,d-1,-b,-a,y+1,n2)
  else:
   w=-R(B2,1-t,d-1,-a-1,-a,y+1,n2)
   if w>a:w=-R(B2,1-t,d-1,-b,-a,y+1,n2)
  if w>a:
   a=w;f=h
   if a>=b:
    l=KL.setdefault(y,[])
    if h not in l:l.insert(0,h);del l[2:]
    if not H(h):HI[(h[0],h[-1])]=HI.get((h[0],h[-1]),0)+d*d
    break
 if len(TT)<300000:TT[e]=(d,0 if a>a0 and a<b else 1 if a>=b else 2,a,f)
 return a
def X(B,t,l,n):
 h=[tuple(O(v[i:i+2]) for i in range(0,len(v),2)) for v in l]
 if len(h)==1:return l[0]
 global U
 b=h[0];o=h[:];d=1
 try:
  while d<=40:
   U=0;a=-M-1;c=None
   for p in o:
    B2=Y(B,t,p);n2=0 if H(p) else n+1;w=-R(B2,1-t,d-1,-M-1,-a,1,n2)
    if w>a:a=w;c=p
   if c is not None:b=c;o.remove(b);o.insert(0,b)
   d+=1
 except Z:pass
 return ''.join(W(s) for s in b)
while (g:=P('/game',{}))['status']!='done':
 while g['status']=='your_move':
  B,t,n=F(g['position']);g=P('/move',{'game':g['game'],'move':X(B,t,g['legal_moves'],n)})
