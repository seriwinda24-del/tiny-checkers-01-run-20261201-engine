import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
R=[s//4 for s in range(32)]
C=[(s%4)*2+(s//4&1) for s in range(32)]
def S(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
NB=[];JM=[]
for s in range(32):
 r,c=R[s],C[s];nb=[];jm=[]
 for dr,dc in ((-1,-1),(-1,1),(1,-1),(1,1)):
  t=S(r+dr,c+dc)
  if t>=0:nb.append((t,dr))
  m=S(r+dr,c+dc);l=S(r+2*dr,c+2*dc)
  if m>=0 and l>=0:jm.append((m,l,dr))
 NB.append(nb);JM.append(jm)
def ow(p,d):return p and (p<3)==(d>0)
def en(p,d):return p and (p<3)!=(d>0)
def jc(b,s,q,p,pa,cp,out):
 f=0
 for m,l,dr in JM[q]:
  v=b[m]
  if v and en(v,s) and not b[l] and (p%2==0 or dr==s):
   f=1;b[q]=0;b[m]=0
   cr=p%2==1 and ((s>0 and R[l]==7)or(s<0 and R[l]==0))
   np=p+1 if cr else p;b[l]=np
   if cr:out.append((pa+(l,),cp+(m,)))
   else:jc(b,s,l,np,pa+(l,),cp+(m,),out)
   b[l]=0;b[m]=v;b[q]=p
 if not f and cp:out.append((pa,cp))
def gen(b,s):
 out=[]
 for q in range(32):
  p=b[q]
  if p and ow(p,s):jc(b,s,q,p,(q,),(),out)
 if out:return out
 for q in range(32):
  p=b[q]
  if p and ow(p,s):
   for t,dr in NB[q]:
    if not b[t] and (p%2==0 or dr==s):out.append(((q,t),()))
 return out
def ev(b,s):
 t=0
 for q,p in enumerate(b):
  if p==1:t+=100+8*R[q]+(5 if R[q]==0 else 0)+(3 if 1<C[q]<6 else 0)
  elif p==2:t+=300+(6 if 2<R[q]<6 and 1<C[q]<6 else 0)
  elif p==3:t-=100+8*(7-R[q])+(5 if R[q]==7 else 0)+(3 if 1<C[q]<6 else 0)
  elif p==4:t-=300+(6 if 2<R[q]<6 and 1<C[q]<6 else 0)
 return t*s
TT={};K={};N=[0];LIM=30000
class Ab(Exception):pass
def do(b,m,s):
 pa,cp=m;st=pa[0];e=pa[-1];p=b[st];b[st]=0;vs=[]
 for c in cp:vs.append(b[c]);b[c]=0
 cr=p%2==1 and ((s>0 and R[e]==7)or(s<0 and R[e]==0))
 b[e]=p+1 if cr else p
 return p,vs
def un(b,m,s,p,vs):
 pa,cp=m;b[pa[-1]]=0;b[pa[0]]=p
 for c,v in zip(cp,vs):b[c]=v
def qs(b,s,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise Ab
 ms=gen(b,s)
 if not ms:return -9999+pl
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 if pl>14:return a
 cs=[m for m in ms if m[1]]
 if not cs:return a
 cs.sort(key=lambda m:-len(m[1]))
 for m in cs:
  p,vs=do(b,m,s);v=-qs(b,-s,-be,-a,pl+1);un(b,m,s,p,vs)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise Ab
 k=(bytes(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=gen(b,s)
 if not ms:return -9999+pl
 if d<=0:return qs(b,s,a,be,pl)
 ms.sort(key=lambda m:-len(m[1]))
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 kk=K.get(pl)
 if kk and kk in ms:ms.remove(kk);ms.insert(0,kk)
 o=a;bv=-10**9;bm=ms[0]
 for m in ms:
  p,vs=do(b,m,s);v=-sr(b,-s,d-1,-be,-a,pl+1);un(b,m,s,p,vs)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:K[pl]=m;break
 TT[k]=(d,0 if o<bv<be else 1 if bv>=be else 2,bv,bm)
 return bv
def nm(q):return "abcdefgh"[C[q]]+str(R[q]+1)
def st(m):return "".join(nm(q) for q in m[0])
def choose(b,s,legal,H):
 ms=gen(b,s)
 if len(ms)==1:return st(ms[0])
 N[0]=0;sc=[(0,ms[0])]
 try:
  for d in (3,5,7,9,11,13):
   a=-10**9;sc2=[]
   for m in ms:
    p,vs=do(b,m,s);v=-sr(b,-s,d-1,-10**9,-a,1);un(b,m,s,p,vs)
    sc2.append((v,m))
    if v>a:a=v
   sc2.sort(key=lambda x:-x[0]);sc=sc2
 except Ab:pass
 r=st(sc[0][1])
 if H and len(sc)>1 and r[:2]==H[-1][2:] and r[2:]==H[-1][:2] and sc[1][0]>=sc[0][0]-60:r=st(sc[1][1])
 return r if r in legal else legal[0]
def post(p,bo):
 r=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit(p)
def main():
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  TT.clear();H=[]
  while g.get("status")=="your_move":
   pos=g["position"];f=pos.split();b=[0 if c=="." else "bBwW".index(c)+1 for c in f[0]]
   s=1 if f[1]=="b" else -1
   try:mv=choose(b,s,g["legal_moves"],H) if int(f[2])<38 else g["legal_moves"][0]
   except Exception:mv=g["legal_moves"][0]
   H.append(mv);g=post("/move",{"game":g["game"],"move":mv})
if __name__=="__main__":main()
