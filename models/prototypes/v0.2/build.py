"""NEW • matluck VO2Max_v2 • GPL-3.0 • 2026-12-18
Dry layout fixture only. Openable dry channel and inert pack dummy. Never attach a mask or power.
Run with CadQuery 2.7.0. All dimensions in mm.
"""
from pathlib import Path
from itertools import combinations, product
import cadquery as cq
import numpy as np

out = Path(__file__).parent
S = cq.Solid
def box(x,y,z,w,d,h):
    return S.makeBox(w,d,h,(x,y,z))

def pin(x,y,z,h,r):
    return S.makeCylinder(r,h,(x,y,z))

def drill(shape, pattern):
    return shape.cut(*(pin(x,y,-1,50,1.7) for x,y in pattern)).clean()

# Datum at head centre. Keep the original flange pitch, change to M3 through bolts.
head = list(product((-19.5,19.5),(-11.25,11.25)))
pack = list(product((-32,32),(29,55)))
base = drill(box(-38,-18,0,76,80,4),head+pack)
# Dry reference geometry, open at both ends. Channel runs from -X to +X.
profile = [(-37,6),(-19,6),(-10,4),(-2,4),(29,6),(37,6)]
outline = profile+[(x,-y) for x,y in reversed(profile)]
void = cq.Workplane("XY",origin=(0,0,8)).polyline(outline).close().extrude(11).val()
channel = drill(box(-36,-16,4,72,32,14).cut(void),head)
taps = (-25,-6)
lid = drill(box(-36,-16,18,72,32,4),head)
for x in taps:
    lid = lid.fuse(pin(x,0,22,8,3)).cut(pin(x,0,17,14,1)).clean()
# Removable tray and separate cover. No wire openings or live contacts.
w,d,h = 50,25,16
gap = 0.5
assert 0 < gap <= 1 and w+2*gap <= 52 and d+2*gap <= 30
dummy = box(-w/2,42-d/2,7,w,d,h)
tray = box(-37,24,4,74,36,h+3+gap).cut(
    box(-w/2-gap,42-d/2-gap,7,w+2*gap,d+2*gap,h+2))
tray = drill(tray,pack)
cover = drill(box(-37,24,7+h+gap,74,36,3),pack)
parts = dict(Basis=base, Kanal=channel, Druckplatte=lid, Fach=tray, Block=dummy, Deckel=cover)

def require(condition, label):
    if not condition:
        raise ValueError(label)

def check_mesh(path):
    faces = np.fromfile(path,dtype='3f4,(3,3)f4,u2',offset=84)['f1'].astype(float)
    _,ids = np.unique(faces.reshape(-1,3),axis=0,return_inverse=True)
    ids = ids.reshape(-1,3)
    edges = np.stack((ids,np.roll(ids,1,1)),axis=2).reshape(-1,2)
    _,counts = np.unique(np.sort(edges,axis=1),axis=0,return_counts=True)
    normals = np.cross(faces[:,1]-faces[:,0],faces[:,2]-faces[:,0])
    require(np.all(counts==2) and np.all(np.linalg.norm(normals,axis=1)>0),path)
    require(np.sum(normals*faces[:,0])>0 and abs(faces[:,:,2].min())<1e-5,path)
    print(path.name,len(faces),'triangles')

for name,shape in parts.items():
    require(shape.isValid() and len(shape.Solids())==1,name)
    z = shape.BoundingBox().zmin
    path = out/(name+'.stl')
    shape.translate((0,0,-z)).exportStl(str(path),0.015,0.12,relative=False)
    check_mesh(path)
for a,b in combinations(parts,2):
    require(parts[a].intersect(parts[b]).Volume()<1e-6,(a,b))
for x,y in head+pack:
    for name,shape in parts.items():
        require(shape.intersect(pin(x,y,-1,48,1.5)).Volume()<1e-6,(x,y,name))
    top = 22 if (x,y) in head else 10+h+gap
    for shape in parts.values():
        require(shape.intersect(pin(x,y,top,45,3.0)).Volume()<1e-6,'head clearance')
# Continuous vertical lift after removing fasteners. Block requires lid removal.
for name in ['Druckplatte','Kanal','Deckel','Block','Fach']:
    b = parts[name].BoundingBox()
    sweep = box(b.xmin,b.ymin,b.zmin,b.xlen,b.ylen,100)
    for other in set(parts)-{name}:
        if name=='Kanal' and other=='Druckplatte': continue
        if name in ('Block','Fach') and other=='Deckel': continue
        if name=='Fach' and other=='Block': continue
        require(sweep.intersect(parts[other]).Volume()<1e-6,(name,other))
for x in taps:
    for part in (lid,channel):
        require(part.intersect(pin(x,0,8.1,23,0.99)).Volume()<1e-6,'tap occlusion')
for x,width in [(-25,12),(-6,8),(32,12)]:
    sample = box(x-0.5,-8,8,1,16,10)
    require(abs(160-channel.intersect(sample).Volume()-10*width)<1e-5,'section')
print('PASS: 15 solid pairs, 8 bolt axes and head envelopes, 5 vertical lift paths')
print('PASS: 2 straight taps, channel sections 120 / 80 / 120 mm²')
cq.exporters.export(cq.Compound.makeCompound(list(parts.values())),str(out/'Montage.step'))
