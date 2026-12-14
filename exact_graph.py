from fractions import Fraction as F
import networkx as nx
def graph(G):
 G=nx.convert_node_labels_to_integers(G);adj=[sorted(G.neighbors(i)) for i in range(len(G))]
 return G,adj,max(map(len,adj)),[sorted(c) for c in nx.connected_components(G)]

def exact(G,x):
 n=len(G);d=max(dict(G.degree()).values());M=[[F(int(i==j))+F(4,d)*(G.degree(i)*int(i==j)-int(G.has_edge(i,j))) for j in range(n)]+[F(float(x[i]))] for i in range(n)]
 for i in range(n):
  k=next(k for k in range(i,n) if M[k][i]);M[i],M[k]=M[k],M[i];a=M[i][i];M[i]=[z/a for z in M[i]]
  for j in range(n):
   if j!=i:
    a=M[j][i];M[j]=[u-a*v for u,v in zip(M[j],M[i])]
 return [v[-1] for v in M]
