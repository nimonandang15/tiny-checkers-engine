import json,os,urllib.request as u
T=range(32)
F=[(i%4)*2+(i//4)%2 for i in T]
K=[i//4 for i in T]
def I(f,r):return r*4+(f-r%2)//2
M=[I(F[s],7-K[s]) for s in T]
J=[];S=[]
for s in T:
 f,r=F[s],K[s];j=[];t=[]
 for a in-1,1:
  for b in-1,1:
   x,y=f+a,r+b
   if 0<=x<8 and 0<=y<8:
    d=I(x,y);t.append((d,b));x+=a;y+=b
    if 0<=x<8 and 0<=y<8:j.append((d,I(x,y),2*b))
 J.append(j);S.append(t)
A=[100+K[s]*7+min(F[s],7-F[s],2)*2+6*(K[s]==0) for s in T]
C=[212-abs(2*F[s]-7)-abs(2*K[s]-7) for s in T]
V=[0,A,C,[A[x] for x in M],[C[x] for x in M]]
Z=[[(p*32+s)*2654435761 for s in T]for p in range(5)]
Y=1<<63
b=[0]*32;ev=0;h=0;tt={};nd=0;NC=45000;D=11;IN=10**9
class E(Exception):pass
def G(s,p,d,pa,ta,o):
 f=0
 for m,t,r in J[s]:
  if p%2 and(r<0)==(d==0):continue
  if b[m]and(b[m]-1)//2!=d and b[t]==0:
   f=1;q=b[m];b[s]=0;b[m]=0;b[t]=p
   if(p==1 and t>=28)or(p==3 and t<4):o.append((pa+(t,),ta+(m,)))
   else:G(t,p,d,pa+(t,),ta+(m,),o)
   b[s]=p;b[m]=q;b[t]=0
 if not f and ta:o.append((pa,ta))
def gen(d,c=0):
 o=[]
 for s in T:
  if(b[s]-1)//2==d:G(s,b[s],d,(s,),(),o)
 if o or c:return o
 q=[]
 for s in T:
  p=b[s]
  if(b[s]-1)//2==d:
   for t,r in S[s]:
    if p%2 and(r<0)==(d==0):continue
    if b[t]==0:q.append(((s,t),()))
 return q
def ap(m):
 global ev,h
 pa,ta=m;s0,s1=pa[0],pa[-1];p=b[s0];g=1-2*(p>2)
 ev-=g*V[p][s0];h^=Z[p][s0];c=[]
 for x in ta:
  q=b[x];b[x]=0;c.append(q);ev-=(1-2*(q>2))*V[q][x];h^=Z[q][x]
 b[s0]=0;p2=p
 if p==1 and s1>=28:p2=2
 elif p==3 and s1<4:p2=4
 b[s1]=p2;ev+=g*V[p2][s1];h^=Z[p2][s1];h^=Y
 return(p,p2,c)
def un(m,i):
 global ev,h
 pa,ta=m;s0,s1=pa[0],pa[-1];p,p2,c=i;g=1-2*(p>2)
 ev-=g*V[p2][s1];h^=Z[p2][s1];b[s1]=0;b[s0]=p
 ev+=g*V[p][s0];h^=Z[p][s0]
 for x,q in zip(ta,c):
  b[x]=q;ev+=(1-2*(q>2))*V[q][x];h^=Z[q][x]
 h^=Y
def od(mv,d,tm):
 o=[]
 for m in mv:
  pa,ta=m
  if m==tm:v=10**7
  elif ta:
   v=1000
   for x in ta:v+=1000*(2-b[x]%2)
  else:v=V[b[pa[0]]][pa[1]]-V[b[pa[0]]][pa[0]]
  o.append((-v,m))
 return[m for _,m in sorted(o)]
def qs(a,be,d,pl,nc):
 global nd
 nd+=1
 if nd>NC:raise E
 if nc>=40:return 0
 s=ev*(1-2*d)
 if s>=be:return be
 if s>a:a=s
 c=gen(d,1)
 if not c:return -100000+pl if not gen(d) else a
 for m in od(c,d,None):
  i=ap(m);v=-qs(-be,-a,1-d,pl+1,0);un(m,i)
  if v>=be:return be
  if v>a:a=v
 return a
def se(de,a,be,d,pl,nc):
 global nd
 nd+=1
 if nd>NC:raise E
 if nc>=40:return 0
 if de<=0:return qs(a,be,d,pl,nc)
 tm=None;e=tt.get(h)
 if e:
  ed,es,ef,em=e
  if ed>=de:
   s=es-pl if es>99000 else es+pl if es<-99000 else es
   if ef==0:return s
   if ef==1 and s>=be:return s
   if ef==2 and s<=a:return s
  tm=em
 mv=gen(d)
 if not mv:return-100000+pl
 mv=od(mv,d,tm);bs=-IN;bm=mv[0];x=a
 for m in mv:
  i=ap(m);v=-se(de-1,-be,-x,1-d,pl+1,0 if m[1] else nc+1);un(m,i)
  if v>bs:bs=v;bm=m
  if v>x:x=v
  if x>=be:break
 tt[h]=(de,bs+pl if bs>99000 else bs-pl if bs<-99000 else bs,2 if bs<=a else 1 if bs>=be else 0,bm)
 return bs
def ch(p32,d,lg,nc):
 global ev,h,nd,b
 if len(lg)==1:return lg[0]
 if len(tt)>2e5:tt.clear()
 b=['.bBwW'.index(c)for c in p32]
 ev=0;h=0
 for s in T:
  p=b[s]
  if p:ev+=V[p][s] if p<3 else-V[p][s];h^=Z[p][s]
 if d:h^=Y
 mv=[]
 for m in lg:
  q=[I(ord(m[i])-97,int(m[i+1])-1)for i in range(0,len(m),2)];ta=[]
  for x,y in zip(q,q[1:]):
   if abs(K[y]-K[x])==2:ta.append(I((F[x]+F[y])//2,(K[x]+K[y])//2))
  mv.append((tuple(q),tuple(ta)))
 nd=0;bs=mv[0]
 try:
  for z in range(1,D+1):
   cb=None;cv=-IN;x=-IN
   for m in od(mv,d,bs):
    i=ap(m);v=-se(z-1,-IN,-x,1-d,1,0 if m[1] else nc+1);un(m,i)
    if v>cv:cv=v;cb=m
    if v>x:x=v
   if cb:bs=cb
 except E:pass
 return ''.join(chr(97+F[s])+str(K[s]+1)for s in bs[0])
Q=os.environ['MAKEFUN_ENV_URL']
def po(p,y):
 r=u.Request(Q+p,json.dumps(y).encode(),{'content-type':'application/json'})
 with u.urlopen(r) as s:return json.load(s)
while 1:
 g=po('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  ps=g['position'].split()
  m=g['legal_moves'][0] if len(g['legal_moves'])==1 else ch(ps[0],ps[1]!='b',g['legal_moves'],int(ps[2]))
  g=po('/move',{'game':g['game'],'move':m})
