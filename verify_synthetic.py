from pathlib import Path
from fractions import Fraction as F
import json,sys,time
import numpy as np,networkx as nx
r=Path(__file__).resolve().parent;p=r
from exact_graph import graph,exact
def test(adj,d,C,x,y,J=4,ks=(1,5,10,20,50),truth=None):
 n=len(x);rat=[float(a).as_integer_ratio() for a in np.r_[x,y]];den=max(b for a,b in rat);a=[u*(den//v) for u,v in rat];xx,yy=a[:n],a[n:];D=d*den
 def B(v):return [(d-len(ns))*v[i]+sum(v[j] for j in ns) for i,ns in enumerate(adj)]
 rr=[d*(yy[i]-xx[i])+4*(d*yy[i]-B(yy)[i]) for i in range(n)] if False else [d*(yy[i]-xx[i])+4*(len(ns)*yy[i]-sum(yy[j] for j in ns)) for i,ns in enumerate(adj)]
 W0=rr;W1=[4*v for v in B(rr)];Z0=[0]*n;Z1=[d*v for v in rr]
 A0,A1=1,5*d
 order=sorted(range(n),key=lambda i:(-yy[i],i));ks=[k for k in ks if k<n];lo=[None]*n;hi=[None]*n;out=[]
 for j in range(J+1):
  D1=D*A0
  # Exact residual identity using independently computed sparse A.
  AZ=[d*z+4*(len(ns)*z-sum(Z0[k] for k in ns)) for z,ns in zip(Z0,adj)]
  assert all(d*A0*v==d*w+az for v,w,az in zip(rr,W0,AZ))
  z=[F(v,den)-F(w,D1) for v,w in zip(yy,Z0)]
  for c in C:
   l,h=min(W0[i] for i in c),max(W0[i] for i in c)
   for i in c:
    a,b=z[i]-F(h,D1),z[i]-F(l,D1)
    lo[i]=a if lo[i] is None else max(lo[i],a);hi[i]=b if hi[i] is None else min(hi[i],b)
    assert lo[i]<=hi[i]
    if truth is not None:assert lo[i]<=truth[i]<=hi[i]
  def decision(P,Q):
   v=min(lo[i] for i in P)>max(hi[i] for i in Q)
   if v and truth is not None:assert min(truth[i] for i in P)>max(truth[i] for i in Q)
   return int(v)
  out.append(dict(top={str(k):decision(order[:k],order[k:]) for k in ks},adjacent=sum(decision([i],[k]) for i,k in zip(order,order[1:]))))
  # certified spectral contraction by T_j(5/4)
  assert sum(w*w for w in W0)*((4**j+1)**2)<=sum(v*v for v in rr)*A0*A0*4**(j+1)
  W0,W1=W1,[8*w-(4*d)**2*v for w,v in zip(B(W1),W0)]
  Z0,Z1=Z1,[8*w-(4*d)**2*v+2*d*A1*u for w,v,u in zip(B(Z1),Z0,rr)]
  A0,A1=A1,10*d*A1-(4*d)**2*A0
 return out
rng=np.random.default_rng(1812);checks=0
for n in range(3,11):
 for j in range(15):
  G=nx.gnp_random_graph(n,.35,seed=int(rng.integers(2**30)));G.add_edge(0,1);G,adj,d,C=graph(G);x=rng.integers(-8,9,n)/8;truth=exact(G,x);y=np.array([float(a) for a in truth])+rng.integers(-8,9,n)/8
  test(adj,d,C,x,y,4,range(1,n),truth);checks+=1

assert checks==120
print('PASS',checks,'synthetic exact systems')
