import json,os,http.client as H
V=os.environ["MAKEFUN_ENV_URL"]
C=H.HTTPConnection(*V[7:].split(":"))
B=[1<<i for i in range(64)]
JB,JW,JK,SB,SW,SK=([[] for _ in range(64)]for _ in range(6))
RB=[0,4,10,18,28,40,55,0];FB=[0,2,5,5,5,5,2,0]
PM=[0]*64;PK=[0]*64;NB=[0]*64
for s in range(64):
 r,f=divmod(s,8)
 PM[s]=RB[r]+FB[f];PK[s]=9-abs(2*r-7)-abs(2*f-7)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   t=x*8+y;NB[s]|=B[t];(SB if a>0 else SW)[s].append(t);SK[s].append(t)
   if 0<=x+a<8 and 0<=y+b<8:
    j=(t,(x+a)*8+y+b);(JB if a>0 else JW)[s].append(j);JK[s].append(j)
def E(bm,bk,wm,wk,t):
 p=24-(bm|bk|wm|wk).bit_count()
 k=130+7*p
 s=0
 for x,v,q in((bm,100,PM),(bk,k,PK),(wm,-100,PM),(wk,-k,PK)):
  while x:
   b=x&-x;i=b.bit_length()-1;x^=b;s+=v+q[i if v>0 else 63-i]
 s+=s*p//64
 return s+3 if t==0 else 3-s
def J(st,t,s,l,m,man):
 bm,bk,wm,wk=st
 if t==0:
  if man:bm^=B[s];bm|=B[l]
  else:bk^=B[s];bk|=B[l]
  if wm>>m&1:wm^=B[m]
  else:wk^=B[m]
 else:
  if man:wm^=B[s];wm|=B[l]
  else:wk^=B[s];wk|=B[l]
  if bm>>m&1:bm^=B[m]
  else:bk^=B[m]
 return bm,bk,wm,wk
def D(st,t,s,man,path,out):
 bm,bk,wm,wk=st
 en=wm|wk if t==0 else bm|bk
 oc=bm|bk|wm|wk
 Jt=(JB if t==0 else JW)[s] if man else JK[s]
 an=0
 for m,l in Jt:
  if en>>m&1 and not oc>>l&1:
   an=1
   if man and (l>55 if t==0 else l<8):out.append(path+(l,))
   else:D(J(st,t,s,l,m,man),t,l,man,path+(l,),out)
 if not an and len(path)>1:out.append(path)
def G(st,t):
 bm,bk,wm,wk=st;out=[]
 om=bm if t==0 else wm;ok=bk if t==0 else wk
 en=wm|wk if t==0 else bm|bk
 x=om|ok
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b
  if en&NB[s]:D(st,t,s,1 if om>>s&1 else 0,(s,),out)
 if out:return out
 oc=bm|bk|wm|wk
 x=om|ok
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b
  for d in SK[s] if ok>>s&1 else (SB if t==0 else SW)[s]:
   if not oc>>d&1:out.append((s,d))
 return out
def Y(st,t,p):
 bm,bk,wm,wk=st;s=p[0];d=p[-1];c=0
 for a,b in zip(p,p[1:]):
  if abs(a//8-b//8)==2:c|=B[(a+b)//2]
 if t==0:
  if bm>>s&1:
   bm&=~B[s]
   if d>55:bk|=B[d]
   else:bm|=B[d]
  else:bk&=~B[s];bk|=B[d]
  wm&=~c;wk&=~c
 else:
  if wm>>s&1:
   wm&=~B[s]
   if d<8:wk|=B[d]
   else:wm|=B[d]
  else:wk&=~B[s];wk|=B[d]
  bm&=~c;bk&=~c
 return bm,bk,wm,wk
MT=10**5;TT={};HI=[[0]*64 for _ in range(64)]
N=0;BD=40000;RM=None
X=Exception
def S(st,t,d,a,b,ply):
 global N,RM
 N+=1
 if N>BD:raise X
 key=st+(t,);e=TT.get(key)
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and e[1]>=b or e[2]==2 and e[1]<=a):return e[1]
 ms=G(st,t)
 if not ms:return -MT+ply
 if d<=0:return W(st,t,a,b,ply,ms)
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 ms.sort(key=lambda p:(-len(p),-HI[p[0]][p[-1]]))
 a0=a;best=-MT-1;bmv=ms[0]
 for m in ms:
  v=-S(Y(st,t,m),1-t,d-1,-b,-a,ply+1)
  if v>best:best=v;bmv=m
  if v>a:a=v
  if a>=b:
   if abs(m[0]//8-m[1]//8)==1:HI[m[0]][m[-1]]+=d*d
   break
 TT[key]=(d,best,2 if best<=a0 else 1 if best>=b else 0,bmv)
 if ply==0:RM=bmv
 return best
def W(st,t,a,b,ply,ms):
 global N
 N+=1
 if N>BD:raise X
 if not ms:return -MT+ply
 if abs(ms[0][0]//8-ms[0][1]//8)!=2:return E(*st,t)
 sp=E(*st,t)
 if sp>=b:return b
 if sp>a:a=sp
 for m in ms:
  ns=Y(st,t,m)
  v=-W(ns,1-t,-b,-a,ply+1,G(ns,1-t))
  if v>a:a=v
  if a>=b:break
 return a
def K(st,t):
 global N,RM
 ms=G(st,t)
 if len(ms)<2:return ms[0] if ms else(0,0)
 N=0;RM=ms[0]
 if len(TT)>250000:TT.clear()
 for d in range(1,20):
  try:S(st,t,d,-MT-1,MT+1,0)
  except X:break
 return RM
def R(pos):
 q=pos.split();z=[0]*4
 for i,ch in enumerate(q[0]):
  k="bBwW".find(ch)
  if k>=0:z[k]|=B[(i//4)*8+2*(i%4)+((i//4)&1)]
 return tuple(z),0 if q[1]=='b' else 1
def T(p,b):
 C.request("POST",p,json.dumps(b),{"Content-Type":"application/json"})
 r=C.getresponse();d=r.read()
 if r.status!=200:raise Exception(r.status)
 return json.loads(d)
while True:
 g=T("/game",{})
 if g.get("status")=="done":break
 while g["status"]=="your_move":
  st,t=R(g["position"])
  mv=K(st,t)
  ms=''.join(chr(97+s%8)+str(s//8+1)for s in mv)
  try:g=T("/move",{"game":g["game"],"move":ms})
  except X:g=T("/move",{"game":g["game"],"move":g["legal_moves"][0]})
