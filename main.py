import json as j,os
from urllib.request import Request as R,urlopen as U
F='abcdefgh'
S=[-1]*128;T=[-1]*128
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=(1,1,-1,-1)[d];b=(-1,1,-1,1)[d];x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[s*4+d]=x*4+(y>>1)
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:T[s*4+d]=x*4+(y>>1)
P=[0]*32;K=[0]*32;W=[0,0,2,4,7,11,16,0]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);m=W[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f%7<1:m-=1
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 P[s]=m;c=min(f,7-f)+min(r,7-r);K[s]=3*c-6
N=[0];TT={};KI=[0]*512;HI=[0]*2048;B=30000;KING=150;MAN=100
class NodeLimit(Exception):pass
def n(s):return F[(s&3)*2+((s>>2)&1)]+str((s>>2)+1)
def pa(p):
 q=p.split();b=w=k=0
 for i,c in enumerate(q[0]):
  if c=='.':continue
  m=1<<i
  if c=='b':b|=m
  elif c=='B':b|=m;k|=m
  elif c=='w':w|=m
  else:w|=m;k|=m
 return b,w,k,0 if q[1]=='b' else 1,int(q[2])
def ju(s,g,a,z,o,t,v,h,o2,c):
 y=0
 for d in range(a,z+1):
  l=T[s*4+d]
  if l<0 or o>>l&1:continue
  m=S[s*4+d]
  if not t>>m&1:continue
  y=1;u=v|(1<<m)
  if not g and c>>l&1:o2.append((h+(l,),u))
  else:ju(l,g,a,z,o&~(1<<m),t&~(1<<m),u,h+(l,),o2,c)
 if not y and v:o2.append((h,v))
 return y
def ge(b,w,k,e):
 u=b if e==0 else w;t=w if e==0 else b;o=b|w;c=15<<28 if e==0 else 15;z=[];y=[]
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;g=k>>s&1;f=(0,3)if g else((0,1)if e==0 else(2,3))
  if ju(s,g,f[0],f[1],o&~l,t,0,(s,),z,c):continue
  for d in range(f[0],f[1]+1):
   q=S[s*4+d]
   if q>=0 and not o>>q&1:y.append(((s,q),0))
 return(z,1)if z else(y,0)
def ap(b,w,k,e,h,c):
 f=h[0];t=h[-1]
 if e==0:
  w&=~c;k&=~c;g=k>>f&1;b&=~(1<<f)
  if g:k&=~(1<<f);k|=1<<t
  elif t>=28:k|=1<<t
  b|=1<<t
 else:
  b&=~c;k&=~c;g=k>>f&1;w&=~(1<<f)
  if g:k&=~(1<<f);k|=1<<t
  elif t<4:k|=1<<t
  w|=1<<t
 return b,w,k
def ev(b,w,k):
 s=0;v=0;m=b
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if k>>q&1:v+=KING;s+=K[q]
  else:v+=MAN;s+=P[q]
 m=w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if k>>q&1:v-=KING;s-=K[31-q]
  else:v-=MAN;s-=P[31-q]
 return v+s+v*(24-b.bit_count()-w.bit_count())//96
def od(b,w,k,e,v,y,t):
 def ky(x):
  h,c=x;u=(e==0 and h[-1]>=28)or(e==1 and h[-1]<4)
  if x==t:return 1<<30
  if c:return(1<<28)+c.bit_count()*16+(c&k).bit_count()*8+u
  if u:return 1<<26
  q=h[0]|h[-1]<<5
  if KI[y*2]==q or KI[y*2+1]==q:return 1<<25
  return HI[e*1024+(h[0]<<5)+h[-1]]
 return sorted(v,key=ky,reverse=True)
def se(b,w,k,e,d,a,z,y,q,g):
 N[0]+=1
 if N[0]>B:raise NodeLimit
 if q>=40 or g>=400:return 0
 v,c=ge(b,w,k,e)
 if not v:return -100000+y
 if d<=0 and not c:
  r=ev(b,w,k);return r if e==0 else -r
 if d<0:d=0
 t=TT.get((b,w,k,e));m=None
 if t and t[0]>=d:
  s,f=t[1],t[2]
  if f==1:return s
  if f==2 and s>=z:return s
  if f==3 and s<=a:return s
  m=t[3]
 v=od(b,w,k,e,v,y,m);x=a;B_=-100001;M=v[0]
 for h,cap in v:
  nb,nw,nk=ap(b,w,k,e,h,cap)
  s=-se(nb,nw,nk,e^1,d-1,-z,-x,y+1,0 if cap else q+1,g+1)
  if s>B_:B_=s;M=(h,cap)
  if s>x:x=s
  if x>=z:
   q2=h[0]|h[-1]<<5
   if not cap:
    if KI[y*2]!=q2:KI[y*2+1]=KI[y*2];KI[y*2]=q2
    HI[e*1024+(h[0]<<5)+h[-1]]+=d*d
   break
 if len(TT)>200000:TT.clear()
 TT[(b,w,k,e)]=(d,B_,3 if B_<=a else 2 if B_>=z else 1,M)
 return B_
def ro(b,w,k,e,d,q,g):
 v=od(b,w,k,e,ge(b,w,k,e)[0],0,None);a=-100001;B_=None;C=-100001
 for h,cap in v:
  nb,nw,nk=ap(b,w,k,e,h,cap)
  s=-se(nb,nw,nk,e^1,d-1,-100001,-a,1,0 if cap else q+1,g+1)
  if s>C:C=s;B_=(h,cap)
  if s>a:a=s
 return C,B_
def ch(p,g):
 b,w,k,e,q=pa(p);v=ge(b,w,k,e)[0]
 if len(v)==1:return ''.join(n(s) for s in v[0][0])
 N[0]=0;B_=v[0];L=0
 for d in range(1,13):
  if d>1 and N[0]+3*L>B:break
  n0=N[0]
  try:
   _,m=ro(b,w,k,e,d,q,g);B_=m;L=N[0]-n0
  except NodeLimit:break
 return ''.join(n(s) for s in B_[0])
V=os.environ.get('MAKEFUN_ENV_URL')or 1/0
def po(p,o):
 r=R(V+p,data=j.dumps(o).encode(),headers={'content-type':'application/json'})
 with U(r)as s:return j.load(s)
while 1:
 g=po('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=po('/move',{'game':g['game'],'move':ch(g['position'],g['plies'])})
