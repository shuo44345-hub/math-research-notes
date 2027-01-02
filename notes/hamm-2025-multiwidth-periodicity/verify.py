"""Exact finite-state certificate for the Hamm multi-width note. Python 3.9+."""
from itertools import product,combinations,permutations
from math import gcd,lcm

Z=(0,0,0)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def egcd(a,b):
 if b==0:return (abs(a),1 if a>=0 else -1,0)
 d,s,t=egcd(b,a%b);return d,t,s-(a//b)*t
def bezout(l):
 d,s,t=egcd(l[0],l[1]);g,u,v=egcd(d,l[2]);assert g==1;return (u*s,u*t,v)
def canonical(a,b):
 n=cross(a,b);g=gcd(*n);assert g
 l=tuple(x//g for x in n)
 if next(x for x in l if x)<0:l=mul(-1,l)
 k=next(i for i in range(3) if l[i]);i,j=[i for i in range(3) if i!=k]
 d,s,t=egcd(a[j],b[j]);assert d
 h=abs(a[i]*b[j]-a[j]*b[i])//d;assert h
 return (l,h,d,(s*a[i]+t*b[i])%h)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(k,a):return tuple(k*x for x in a)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def spread(a):return max(0,*a)-min(0,*a)
def perm(a,p):
 v=(0,*a);return tuple(v[p[i]]-v[p[0]] for i in (1,2,3))
P=list(permutations(range(4)))
C=sorted(set(tuple(z[i+1]-z[0] for i in range(3)) for z in product(range(2),repeat=4)))

class Q:
 def __init__(self,a,b):
  self.a=a;self.b=b
  n=cross(a,b);g=gcd(*n)
  assert g
  l=tuple(x//g for x in n)
  if next(x for x in l if x)!=abs(next(x for x in l if x)):l=mul(-1,l)
  self.l=l
  i,j=next((i,j) for i,j in combinations(range(3),2) if a[i]*b[j]-a[j]*b[i])
  self.i=i;self.j=j
  det=a[i]*b[j]-a[j]*b[i];sgn=1 if det>0 else -1
  self.D=abs(det);self.sgn=sgn
  # find small Bezout vector; finite enumeration primitive l from bounded a,b
  e=bezout(l)
  self.e=e
 def key(self,v):
  h=dot(self.l,v);u=sub(v,mul(h,self.e))
  i,j,a,b,D,s=self.i,self.j,self.a,self.b,self.D,self.sgn
  return (h,s*(u[i]*b[j]-u[j]*b[i])%D,s*(a[i]*u[j]-a[j]*u[i])%D)
 def contains(self,v):
  if dot(self.l,v):return False
  a,b,i,j,D=self.a,self.b,self.i,self.j,self.D
  return (v[i]*b[j]-v[j]*b[i])%D==0 and (a[i]*v[j]-a[j]*v[i])%D==0
 def signature(self,V):return tuple(sorted(v for v in V if self.contains(v)))
 def qadd(self,x,y):return (x[0]+y[0],(x[1]+y[1])%self.D,(x[2]+y[2])%self.D)
 def qsub(self,x,y):return (x[0]-y[0],(x[1]-y[1])%self.D,(x[2]-y[2])%self.D)

def shell_data(sig,Qm,w2):
 # pick maximum in C1
 g0=max(C,key=lambda v:dot(Qm.l,v))
 S=dot(Qm.l,g0);J=S*(2+w2)//2
 assert S>0
 gkey=Qm.key(g0)
 D1={Qm.key(sub(g0,v)):sub(g0,v) for v in C}
 # represent each key by a genuine vector, can be arbitrary in same coset
 D={Z:Z};W=0
 while True:
  E={}
  for x,v in D.items():
   for y,w in D1.items():
    z=Qm.qadd(x,y)
    if z[0]<=J:E.setdefault(z,add(v,w))
  assert D.keys()<=E.keys()
  W+=1
  if E.keys()==D.keys():break
  D=E
 stable=W-1
 B={k:v for k,v in D.items() if Qm.qsub(k,gkey) not in D}
 G=[p for p in P if canonical(perm(Qm.a,p),perm(Qm.b,p))==sig]
 # corrected orientation automorphism
 G=[(p,dot(Qm.l,perm(Qm.e,p))) for p in G]
 assert all(abs(s)==1 for p,s in G)
 period=1
 for p,s in G:
  d=Qm.key(sub(g0,mul(s,perm(g0,p))))
  assert d[0]==0
  e=lcm(Qm.D//gcd(Qm.D,d[1]),Qm.D//gcd(Qm.D,d[2]))
  period=lcm(period,e)
 cnt=[]
 for W in range(period):
  # action on offsets
  todo=set(B)
  n=0
  while todo:
   k=min(todo);v=B[k]
   orbit={Qm.key(add(mul(W,sub(g0,mul(s,perm(g0,p)))),mul(s,perm(v,p)))) for p,s in G}
   assert orbit<=B.keys()
   assert orbit<=todo
   todo-=orbit;n+=1
  cnt.append(n)
 return (Qm.a,Qm.b,Qm.l,S,Qm.D,len(G),stable,len(D),len(B),period,cnt)
def projected_lattices(w2):
 V1=[a for a in product(range(-1,2),repeat=3) if spread(a)==1]
 V2=[a for a in product(range(-2,3),repeat=3) if spread(a)==2]
 Vm=[a for a in product(range(-w2,w2+1),repeat=3) if 2<=spread(a)<=w2]
 Vw=[a for a in Vm if spread(a)==w2]
 Vlo=[a for a in Vm if spread(a)<w2]
 mats={}
 bad=set()
 for a,b in product(V2,Vw):
  if cross(a,b)==Z:continue
  k=canonical(a,b)
  if k in mats or k in bad:continue
  Qm=Q(a,b)
  if any(Qm.contains(v) for v in V1) or any(cross(a,u)!=Z and Qm.contains(u) for u in Vlo):
   bad.add(k);continue
  mats[k]=Qm
 reps=[]
 seen=set()
 for k,Qm in sorted(mats.items()):
  if k in seen:continue
  orbit={canonical(perm(Qm.a,p),perm(Qm.b,p)) for p in P}
  assert orbit<=mats.keys()
  seen.update(orbit)
  reps.append((k,Qm))
 assert seen==mats.keys()
 return len(mats),reps

def conjectured(k,W):
 if k==2:
  return 17 if k==W else (47 if W%2==0 else 45)
 if k==W:
  n=(81*k*k-22*k+80) if k%2==0 else (81*k*k-20*k+27)
  assert n%8==0
  return n//8
 c={(0,0):76,(0,1):56,(1,0):37,(1,1):25}[k%2,W%2]
 n=81*k*k-18*k+c
 assert n%4==0
 return n//4

def main():
 # Old Table 2 in Hamm [1], not a new classification of these entries.
 old=((17,45,47),(87,178,175),(161,320,325),(244,493,490),
      (358,716,721),(482,970,967),(636,1274,1279),
      (801,1609,1606),(995,1994,1999))
 assert len(C)==15
 print("k raw-M M-orbits max-m action-period even-W odd-W")
 for k in range(2,11):
  raw,reps=projected_lattices(k)
  R=[shell_data(sig,Qm,k) for sig,Qm in reps]
  period=lcm(*(r[-2] for r in R))
  m=max(r[6] for r in R)
  vals=[sum(r[-1][w%r[-2]] for r in R) for w in range(period)]
  assert m<=k
  assert period%2==0
  for w,v in enumerate(vals):
   # Any sufficiently large width with this residue has parity w%2.
   assert v==conjectured(k,2*k+4+w)
  assert tuple(conjectured(k,k+j) for j in range(3))==old[k-2]
  print(k,raw,len(reps),m,period,vals[0],vals[1])
 print("All action residues and 27 old Table 2 entries match C5.3.")
 print("Finite stabilization plus the proof gives every W>=k; no extrapolation.")

if __name__=="__main__":
 main()
