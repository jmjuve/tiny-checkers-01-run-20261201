import json,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
Q=lambda s:F[2*(s%4)+(s//4&1)]+str(s//4+1)
K=lambda m:-(m>>10).bit_count()
def post(p,b):
 r=u.Request(U+p,json.dumps(b).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except:sys.exit(1)
S=[];J=[]
for s in range(32):
 r,p=s//4,s%4;f=2*p+(r&1);a=[];c=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8 and f2%2==r2%2:
   d=4*r2+(f2-r2%2)//2;a.append((d,dr))
   r3,f3=r+2*dr,f+2*df
   if 0<=r3<8 and 0<=f3<8 and f3%2==r3%2:c.append((d,4*r3+(f3-r3%2)//2,dr))
 S.append(tuple(a));J.append(tuple(c))
P=[[0]*32 for _ in range(5)]
for s in range(32):
 r,p=s//4,s%4;f=2*p+(r&1);c=6-abs(f*2-7)
 P[1][s]=r*12+c*2+(20 if r==0 else 0)
 P[3][s]=(7-r)*12+c*2+(20 if r==7 else 0)
 P[2][s]=P[4][s]=c*3+(6-abs(r*2-7))*2
E=[[(0,100,140,-100,-140)[v]+P[v][s] for s in range(32)] for v in range(5)]
M=100000
N=[0]
B=[15000]
T={}
H={}
class A(Exception):pass
def caps(b,s,d):
 e=((3,4),(1,2))[d];q=b[s];w=1-d*2;kg=q in(2,4);o=[]
 def f(p,c,a):
  g=False
  for m,t,dr in J[p]:
   if (kg or dr==w) and a[m] in e and a[t]==0:
    g=True
    if (q==1 and t>=28) or (q==3 and t<4):o.append((t,c|1<<m));continue
    v=a[m];a[m]=0;a[p]=0;a[t]=q;f(t,c|1<<m,a);a[t]=0;a[p]=q;a[m]=v
  if not g and c:o.append((p,c))
 z=bytearray(b);f(s,0,z);return o
def gen(b,d):
 m=1+2*d;k=2+2*d;e=((3,4),(1,2))[d];w=1-d*2;C=[];Q2=[]
 for s in range(32):
  v=b[s]
  if v==m or v==k:
   h=False;kg=v==k
   for x,t,dr in J[s]:
    if (kg or dr==w) and b[x] in e and b[t]==0:h=True;break
   if h:
    for x,c in caps(b,s,d):C.append(s|x<<5|c<<10)
   elif kg:Q2+=[s|x<<5 for x,dr in S[s] if b[x]==0]
   else:Q2+=[s|x<<5 for x,dr in S[s] if dr==w and b[x]==0]
 return C if C else Q2
def app(b,m):
 s=m&31;e=m>>5&31;c=m>>10;a=bytearray(b);q=a[s];a[s]=0
 while c:
  t=c&-c;a[t.bit_length()-1]=0;c^=t
 if q==1 and e>=28:q=2
 elif q==3 and e<4:q=4
 a[e]=q;return bytes(a)
def ev(b):return sum(E[v][i] for i,v in enumerate(b) if v)
def sea(b,d,p,a,be,y):
 N[0]+=1
 if N[0]>B[0]:raise A
 v=gen(b,d)
 if not v:return -M+y
 cp=(v[0]>>10)!=0
 if p<=0 and not cp:
  e=ev(b);return e if d==0 else -e
 k=(b,d);n=T.get(k);tm=-1
 if n and n[0]>=p:
  _,s0,f0,m0=n
  if f0==0:return s0
  if f0==1 and s0<=a:return s0
  if f0==2 and s0>=be:return s0
  tm=m0
 if tm>=0:
  try:
   i=v.index(tm);v[0],v[i]=v[i],v[0]
  except ValueError:pass
 elif cp:v.sort(key=K)
 else:v.sort(key=lambda m:-H.get((d,m),0))
 bs=-M;bm=v[0];x=a
 for m in v:
  s=-sea(app(b,m),1-d,p-1,-be,-x,y+1)
  if s>bs:bs=s;bm=m
  if bs>x:x=bs
  if x>=be:H[(d,m)]=H.get((d,m),0)+1;break
 f=0
 if bs<=a:f=1
 elif bs>=be:f=2
 T[k]=(p,bs,f,bm);return bs
C=[0]
def root(b,d):
 v=gen(b,d)
 if len(v)==1:return v[0]
 v.sort(key=K)
 C[0]+=1
 n=32-b.count(0)
 B[0]=50000 if n<=6 else 30000 if n<=10 else 15000
 B[0]=B[0]*(1 if C[0]<400 else .7 if C[0]<700 else .5)
 bm=v[0]
 N[0]=0
 for p in range(1,21):
  try:
   bs=-M;al=-M
   for m in v:
    s=-sea(app(b,m),1-d,p-1,-M,-al,1)
    if s>bs:bs=s;bm=m
    if bs>al:al=bs
   v.remove(bm);v.insert(0,bm)
  except A:break
 return bm
def path(m,b):
 s=m&31;e=m>>5&31;c=m>>10
 if not c:return Q(s)+Q(e)
 q=b[s];d=q>2;en=((3,4),(1,2))[d];w=1-d*2;kg=q in(2,4);pa=[s];a=bytearray(b)
 def f(p,rem):
  if p==e and rem==0:return True
  for x,t,dr in J[p]:
   if (kg or dr==w) and rem>>x&1 and a[x] in en and a[t]==0:
    if (q==1 and t>=28) or (q==3 and t<4):
     if t==e and rem==(1<<x):pa.append(t);return True
     continue
    z=a[x];a[x]=0;a[p]=0;a[t]=q;pa.append(t)
    if f(t,rem&~(1<<x)):return True
    pa.pop();a[t]=0;a[p]=q;a[x]=z
  return False
 f(s,c);return "".join(map(Q,pa))
TR=bytes.maketrans(b".bBwW",bytes(range(5)))
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 T.clear()
 while g["status"]=="your_move":
  pos=g["position"].split()[0].encode().translate(TR)
  side=g["colour"]!="black"
  legal=g["legal_moves"]
  m=root(pos,side)
  mv=path(m,pos)
  if mv not in legal:mv=legal[0]
  g=post("/move",{"game":g["game"],"move":mv})
