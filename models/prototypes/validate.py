from mesh import *
import glob
for name in glob.glob('Druck/*.stl'):
 a=mesh(name[:-4]);v,idx=np.unique(a.reshape(-1,3),axis=0,return_inverse=True);idx=idx.reshape(-1,3)
 e=np.stack((idx,np.roll(idx,1,1)),axis=2).reshape(-1,2)
 _,cnt=np.unique(np.sort(e,axis=1),axis=0,return_counts=True)
 cr=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);nn=np.linalg.norm(cr,axis=1)
 print(name,len(a),'bad edges',sum(cnt!=2),'degenerate',sum(nn==0),'volume',round(np.sum(cr*a[:,0])/6,2),'footprint',round(abs(cr[a[:,:,2].max(1)<.01,2]).sum()/2,1),'low',round(a[:,:,2].min(),4),'overhang mm2',round(nn[(cr[:,2]<-.70711*nn)&(a[:,:,2].min(1)>.2)].sum()/2,1))
