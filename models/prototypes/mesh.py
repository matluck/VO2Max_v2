import numpy as np
from collections import defaultdict
def mesh(name):
 return np.fromfile(name+'.stl',dtype='3f4,(3,3)f4,u2',offset=84)['f1'].astype(float)
def sec(a,k,x):
 adj=defaultdict(list)
 for t in a[(a[:,:,k].min(axis=1)<x)&(a[:,:,k].max(axis=1)>=x)]:
  pts=[]
  for p,q in zip(t,t[[1,2,0]]):
   if (p[k]<x)!=(q[k]<x):
    w=p+(q-p)*(x-p[k])/(q[k]-p[k]);pts.append(tuple(w[[i for i in range(3) if i!=k]].round(6)))
  p,q=pts
  if p!=q:adj[p].append(q);adj[q].append(p)
 while adj:
  pts=[next(iter(adj))]
  while True:
   p=pts[-1];q=adj[p].pop();adj[q].remove(p)
   for i in (p,q):
    if not adj[i]:del adj[i]
   pts.append(q)
   if q==pts[0]:break
  yield np.array(pts)
if __name__=='__main__':
 a=mesh('Main')
 for y in (16.1,22.9,23.9,25.1,26.1,29,33,41,46.9,48,49.2,52,55,56.9):
  for w in sec(a,1,y):
   l=w.min(0);h=w.max(0);area=abs(np.sum(w[:-1,0]*np.diff(w[:,1])-w[:-1,1]*np.diff(w[:,0])))/2
   if l[0]<0<h[0] and l[1]<-20<h[1]:print(y,round(area,2),l.round(2),h.round(2))
