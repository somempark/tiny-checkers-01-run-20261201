import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 with u.urlopen(E+p,data=json.dumps(b).encode())as x:return json.load(x)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 for d in range(4):
  a=1-2*(d>1);b=2*(d&1)-1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+(y>>1)
for s in range(32):
 for d in range(4):
  t=S[s][d]
  if t>=0:J[s][d]=S[t][d]
A=[0,0,2,4,7,11,16,0];M=[0]*32;K=[0]*32
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 M[s]=A[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(8*(f in(2,6))+4*(f==4))*(r==0)
 K[s]=3*(min(f,7-f)+min(r,7-r))-6
CR=(0b1111<<28,15);MT=100000;N=[0];LIM=[0];AB=[0];TT={};KI={};HI={}
D2=[(0,1),(2,3),(0,1,2,3)]
def jp(sq,kg,oc,th,tk,st,cp,sd):
 an=0
 for d in D2[2 if kg else sd]:
  ln=J[sq][d]
  if ln<0 or(oc>>ln)&1:continue
  md=S[sq][d]
  if not(th>>md)&1:continue
  an=1;t=tk|(1<<md)
  if not kg and(CR[sd]>>ln)&1:cp.append((st,ln,t,1))
  else:jp(ln,kg,oc&~(1<<md),th&~(1<<md),t,st,cp,sd)
 if not an and tk:cp.append((st,sq,tk,0))
def G(b,w,k,side):
 us=b if side==0 else w;th=w if side==0 else b;oc=b|w;cp=[]
 m=us
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l;jp(sq,(k>>sq)&1,oc&~(1<<sq),th,0,sq,cp,side)
 if cp:return cp
 q=[];m=us
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l;kg=(k>>sq)&1
  for d in D2[2 if kg else side]:
   t=S[sq][d]
   if t>=0 and not(oc>>t)&1:q.append((sq,t,0,1 if not kg and(CR[side]>>t)&1 else 0))
 return q
def V(b,w,k,side):
 mt=ps=0;m=b
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l
  if(k>>sq)&1:mt+=130;ps+=K[sq]
  else:mt+=100;ps+=M[sq]
 m=w
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l;q=31-sq
  if(k>>sq)&1:mt-=130;ps-=K[q]
  else:mt-=100;ps-=M[q]
 pc=b.bit_count()+w.bit_count();s=mt+ps+mt*(24-pc)//96
 return s if side==0 else-s
def mk(st,mv):
 b,w,k,side,qt,gy=st;fr,to,tk,cr=mv;wk=(k>>fr)&1;x=1<<fr;y=1<<to
 if side==0:b=b^x|y;w&=~tk
 else:w=w^x|y;b&=~tk
 kk=k&~tk
 if wk:kk^=x|y
 elif cr:kk|=y
 return(b,w,kk,side^1,0 if tk else qt+1,gy+1)
def nx(st,d,a,be,pl):
 N[0]+=1
 if LIM[0] and N[0]>=LIM[0]:AB[0]=1;return 0
 b,w,k,side,qt,gy=st
 if qt>=40:return 0
 mv=G(b,w,k,side)
 if not mv:return-MT+pl
 if gy>=400:return 0
 cp=mv[0][2]!=0
 if d<=0 and not cp:return V(b,w,k,side)
 if d<0:d=0
 key=(b,w,k,side,qt);e=TT.get(key);tm=None
 if e:
  s,dd,fl,bm=e
  if dd>=d:
   if fl==1:return s
   if fl==2 and s>=be:return s
   if fl==3 and s<=a:return s
  tm=bm
 def ok(mv):
  fr,to,tk,cr=mv
  if mv==tm:return 6000000
  if tk:return 5000000+100*tk.bit_count()+30*(tk&k).bit_count()+cr
  if cr:return 4000000
  if KI.get((pl,fr,to)):return 3000000
  return HI.get((side,fr,to),0)%3000000
 mv.sort(key=ok,reverse=True);a0=a;be2=-MT-1;bm=mv[0]
 for m in mv:
  sc=-nx(mk(st,m),d-1,-be,-a,pl+1)
  if AB[0]:return 0
  if sc>be2:be2=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if m[2]==0 and not m[3]:
    KI[(pl,m[0],m[1])]=1;HI[(side,m[0],m[1])]=HI.get((side,m[0],m[1]),0)+d*d+1
   break
 TT[key]=(be2,d,3 if be2<=a0 else(2 if be2>=be else 1),bm)
 return be2
def root(st,md,nl):
 mv=G(*st[:4])
 if not mv:return None
 if len(mv)==1:return mv[0]
 od=mv[:];bm=mv[0];N[0]=0
 for d in range(1,md+1):
  LIM[0]=0 if d==1 else nl;AB[0]=0;al=-MT-1;sc={}
  for m in od:
   s=-nx(mk(st,m),d-1,-MT-1,-al,1)
   if AB[0]:break
   sc[m]=s
   if s>al:al=s
  if AB[0]:break
  od.sort(key=sc.get,reverse=True);bm=od[0]
  if sc[bm]>=MT-128:break
 return bm
D=dict(zip("abcdefgh",range(8)))
def inf(t):
 p=[(int(t[i+1])-1)*4+(D[t[i]]>>1)for i in range(0,len(t),2)];tk=0
 for a,b in zip(p,p[1:]):
  if abs(a//4-b//4)==2:
   for d in range(4):
    if J[a][d]==b:tk|=1<<S[a][d];break
 return p[0],p[-1],tk
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();s0=ps[0];b=w=k=0
  for i,ch in enumerate(s0):
   if ch!='.':
    if ch<'a':k|=1<<i
    if ch in'bB':b|=1<<i
    else:w|=1<<i
  st=(b,w,k,0 if ps[1]=="b" else 1,int(ps[2]),g["plies"])
  mv=root(st,12,20000);fr,to,tk,_=mv
  tx=next(c for c in g["legal_moves"] if inf(c)==(fr,to,tk))
  g=P("/move",{"game":g["game"],"move":tx})
