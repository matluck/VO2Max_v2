"""Sample straight-line access in three planar sections. No hygiene validation."""
from pathlib import Path
from mesh import mesh,sec
import numpy as np
from scipy.optimize import linprog
def intervals(polys,x):
 pts=[]
 for w in polys:
  a,b=w[:-1],w[1:];k=(a[:,0]>x)!=(b[:,0]>x)
  a,b=a[k],b[k]
  pts.extend(a[:,1]+(x-a[:,0])*(b[:,1]-a[:,1])/(b[:,0]-a[:,0]))
 return np.array(sorted(pts)).reshape(-1,2)
if __name__=='__main__':
 t=mesh(str(Path(__file__).resolve().parent / 'Druck' / 'Grundkoerper'))
 print(t.min((0,1)),t.max((0,1)))
 # Reverse the v12 STL centering. Y_CAD = 57 - Z_STL.
 t[:,:,0]+=0.75170148
 for off in [0,-.25,.25]:
  polys=[np.column_stack((w[:,0],57-w[:,1])) for w in sec(t,1,-1.57696+off)]
  for i,(end,lo,hi) in enumerate([(-23.6,20,27),(-18.6,33,50)]):
   a=[];b=[];span=[]
   for x in np.linspace(-28.45,end,241):
    walls=intervals(polys,x)
    gaps=[(u,v) for u,v in zip(walls[:-1,1],walls[1:,0]) if u>=lo and v<=hi]
    if len(gaps)!=1: raise ValueError(f'Unexpected geometry at {x}')
    u,v=gaps[0];span.append((u,v))
    a.extend([[x,1,1],[-x,-1,1]]);b.extend([v,-u])
   else:
    # Maximize signed Y clearance for a line y = slope*x + intercept.
    result=linprog([0,0,-1],A_ub=a,b_ub=b,bounds=(None,None))
    if not result.success: raise RuntimeError(result.message)
    print(i+1,off,'start/end',np.round([span[0],span[-1]],3),'margin',round(result.x[2],3))
