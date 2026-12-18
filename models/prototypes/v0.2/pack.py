"""Rebuild the mesh block from the six print-oriented STL files. Python 3 + NumPy."""
import base64, json, pathlib, numpy as np
root=pathlib.Path(__file__).parent
html=root/'VO2Max-3D.html'
def enc(a):
    return base64.b64encode(a.tobytes()).decode('ascii')
data=[]
for name,z in zip(['Basis','Kanal','Druckplatte','Fach','Block','Deckel'],[0,4,18,4,7,23.5]):
    f=np.fromfile(root/(name+'.stl'),dtype='3f4,(3,3)f4,u2',offset=84)['f1']
    p,i=np.unique(f.reshape(-1,3),axis=0,return_inverse=True)
    p[:,2]+=z
    assert len(p)<65536
    data.append([enc(p.astype('<f4')),enc(i.astype('<u2'))])
src=html.read_text(encoding='utf8')
html.write_text(src.split('/*mesh*/')[0]+'/*mesh*/'+json.dumps(data,separators=(',',':'))+'/*end*/'+src.split('/*end*/')[1],encoding='utf8')
