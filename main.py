import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:
  try:return json.load(e)
  except Exception:return{}
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,c) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+c
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y-(x&1))//2
  x+=a;y+=c
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y-(x&1))//2
N=["abcdefgh"[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in range(32)]
V=[0]*160;M=[0]*32;K=[0]*32;A=[0,2,4,7,11,16,22,0]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 M[q]=100+A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)-(1 if f in(0,7) else 0)
 K[q]=130+2*min(f,7-f)+2*min(r,7-r)
for q in range(32):
 m=(7-(q>>2))*4+(q&3)
 V[96+q]=M[q];V[128+q]=K[q];V[32+q]=-M[m];V[q]=-K[m]
def dr(v,s):return range(4) if v in(0,4) else range(2) if s==1 else range(2,4)
def cap(b,i,v,s,p,t,o):
 a=0
 for d in dr(v,s):
  m=S[i*4+d];l=J[i*4+d]
  if l>=0 and b[l]==2 and b[m]!=2 and (b[m]-2)*s<0:
   a=1
   if v==3 and l>=28 or v==1 and l<4:o.append((p+[l],t+[m]))
   else:
    c=b[m];b[i]=2;b[m]=2;b[l]=v
    cap(b,l,v,s,p+[l],t+[m],o)
    b[i]=v;b[m]=c;b[l]=2
 if not a and t:o.append((p,t))
def gen(b,s):
 o=[]
 for i,v in enumerate(b):
  if (v-2)*s>0:cap(b,i,v,s,[i],[],o)
 if o:return o
 for i,v in enumerate(b):
  if (v-2)*s>0:
   for d in dr(v,s):
    t=S[i*4+d]
    if t>=0 and b[t]==2:o.append(([i,t],()))
 return o
def ap(b,w):
 p,t=w;v=b[p[0]];n=b[:];n[p[0]]=2
 for c in t:n[c]=2
 l=p[-1]
 if v==3 and l>=28:v=4
 elif v==1 and l<4:v=0
 n[l]=v
 return n
def ev(b):return sum(V[b[q]*32+q] for q in range(32))
T={};C=[0];BUD=20000;INF=10000
class X(Exception):pass
def qs(b,s,a,be,pl):
 C[0]+=1
 if C[0]>BUD:raise X
 v=ev(b)*s
 if v>=be:return be
 if v>a:a=v
 m=gen(b,s)
 if not m:return -INF+pl
 if not m[0][1]:return a
 m.sort(key=lambda w:-len(w[1]))
 for w in m:
  x=-qs(ap(b,w),-s,-be,-a,pl+1)
  if x>a:a=x
  if a>=be:return a
 return a
def sr(b,s,d,a,be,pl):
 C[0]+=1
 if C[0]>BUD:raise X
 if d<=0:return qs(b,s,a,be,pl)
 k=bytes(b);e=T.get((k,s))
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m=gen(b,s)
 if not m:return -INF+pl
 if e and e[3] in m:m.remove(e[3]);m.insert(0,e[3])
 m.sort(key=lambda w:(-len(w[1]),-(w[0][-1]>>2) if s==1 else w[0][-1]>>2))
 o=a;f=2;g=-INF;bm=m[0]
 for w in m:
  x=-sr(ap(b,w),-s,d-1,-be,-a,pl+1)
  if x>g:g=x;bm=w
  if g>a:a=g
  if a>=be:break
 if g<=o:f=2
 elif a>=be:f=1
 else:f=0
 if len(T)>200000:T.clear()
 T[(k,s)]=(d,g,f,bm)
 return g
def txt(w):return "".join(N[q] for q in w[0])
def choose(pos,legal):
 f=pos.split();b=[{"b":3,"B":4,"w":1,"W":0,".":2}[c] for c in f[0]]
 s=1 if f[1]=="b" else -1
 m=gen(b,s)
 if not m:return legal[0]
 if len(m)==1:return txt(m[0])
 C[0]=0;best=m[0]
 for d in range(1,13):
  try:
   mm=gen(b,s)
   if best in mm:mm.remove(best);mm.insert(0,best)
   a=-INF;g=None
   for w in mm:
    x=-sr(ap(b,w),-s,d-1,-INF,-a,1)
    if x>a:a=x;g=w
   if g:best=g
  except X:break
 return txt(best)
bad=0
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")!="your_move":
  bad+=1
  if bad>5:print("bad /game answer",g,file=sys.stderr);break
  continue
 T.clear()
 while g.get("status")=="your_move":
  n=g["game"];legal=g["legal_moves"]
  best=choose(g["position"],legal)
  cands=[best]+[x for x in legal if x!=best]
  for mv in cands:
   h=post("/move",{"game":n,"move":mv})
   if "game" in h:g=h;break
  else:g=post("/resign",{"game":n})
 print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print("done",file=sys.stderr)
