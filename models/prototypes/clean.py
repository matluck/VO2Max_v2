import os,numpy as np,glob,struct
for f in glob.glob('Druck/*.stl'):
 raw=open(f,'rb').read()
 a=np.frombuffer(raw[84:],dtype='3f4,(3,3)f4,u2')
 v=a['f1'].astype(float);mask=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)>0
 if not mask.all():
  print(f, sum(~mask));open(f,'wb').write(raw[:80]+struct.pack('<I',sum(mask))+a[mask].tobytes())
